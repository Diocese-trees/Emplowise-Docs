#!/usr/bin/env python3
"""Build and package all Emplowise living documents in DOCX, PDF, and PPTX formats.

Usage:
    python tools/brand-kit/build-all-docs.py

Copies verified DOCX/PPTX files from public/downloads/, builds DOCX files for
all docs/*.md and PITCH_DECK.md specs, renders branded vector PDFs via PyMuPDF
(A4 documents + 16:9 widescreen Pitch Deck slides), and populates documents/.
"""

from __future__ import annotations

import html
import importlib.util
import re
import shutil
import sys
import tempfile
from pathlib import Path

import pymupdf
from docx import Document as DocxReader

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
BRAND_DIR = DOCS_DIR / "brand-kit"
DOWNLOADS = ROOT / "exports"
OUT_DOCS = ROOT / "documents"
OUT_DOCX = OUT_DOCS / "docx"
OUT_PDF = OUT_DOCS / "pdf"
OUT_PPTX = OUT_DOCS / "pptx"

_spec = importlib.util.spec_from_file_location("build_docx", ROOT / "generators" / "build_docx.py")
build_docx = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(build_docx)

EXTRA_BRAND_DOCS = [
    ("PITCH_DECK.md", "Emplowise-Pitch-Deck-2026", "Pitch Deck 2026", "Seven focused slides for founders, partners, and advisors"),
]

STRATEGIC_DOCS = [
    ("AUDIT_AND_STRATEGIC_PLAN.md", "Emplowise-UX-Security-Audit-Plan", "UX, UI & Security Audit Plan", "Comprehensive technical and security audit blueprint"),
    ("CONTENT_PILLARS_AND_STRATEGY_BREAKDOWN.md", "Emplowise-Content-Pillars-And-Strategy", "Content Pillars & Strategy 2026", "B2B 4-pillar service matrix and EmploStart product content architecture"),
    ("BOT_ANALYSIS_AND_SLM_PLAN.md", "Emplowise-Bot-SLM-Architecture", "EmploBot SLM Architecture Plan", "Query-first processor, 72-node Dice KB, and QA roadmap"),
    ("GROQ_ASSISTANT_PLAN.md", "Emplowise-Groq-Assistant-Plan", "Groq AI Assistant Architecture", "Free-tier LLM + English/Roman Urdu translation design"),
    ("PLAYBOOK_ANALYSIS_AND_UPGRADE.md", "Emplowise-Playbook-Upgrade-Guide", "Playbook Copy & Pillar Upgrade", "Layman corporate copy alignment across Emplowise pages"),
    ("REPO_TOPOLOGY.md", "Emplowise-Repo-Topology", "Repository Topology & Sync", "Multi-repo workflow across Web, Docs, and EmploStart"),
    ("SONARQUBE_VERCEL_STRATEGIC_PLAN.md", "Emplowise-SonarQube-Vercel-Plan", "SonarQube & Vercel Plan", "Code quality hardening and hosting migration checklist"),
    ("STATIC_HOSTING.md", "Emplowise-Static-Hosting-Guide", "Static Hosting Guide", "GitHub Pages build pipeline and Web3Forms delivery"),
    ("THEME_AND_MOTION.md", "Emplowise-Theme-And-Motion-Spec", "Theme & Motion Specification", "Light, Obsidian Dark, and AMOLED black system rules"),
    ("VERCEL.md", "Emplowise-Vercel-Deployment-Guide", "Vercel Deployment Guide", "Headers, permanent redirects, and static asset caching"),
    ("BACKUP_AND_RESTORE.md", "Emplowise-Backup-And-Restore", "Backup & Restore Playbook", "Snapshot, rollback, and mirror verification steps"),
]

DOC_CSS = """
body {
    font-family: sans-serif;
    font-size: 9.8pt;
    line-height: 1.5;
    color: #1b2220;
    margin: 0;
}
.cover-band {
    border-bottom: 2px solid #065f46;
    padding-bottom: 10px;
    margin-bottom: 14px;
}
.cover-kicker {
    font-size: 7.5pt;
    font-weight: bold;
    text-transform: uppercase;
    color: #065f46;
    margin-bottom: 4px;
}
h1 {
    margin: 0 0 4px 0;
    font-size: 19pt;
    line-height: 1.15;
    color: #0f1916;
}
.cover-sub {
    margin: 0;
    font-size: 10pt;
    color: #4c5753;
}
h2 {
    margin: 16px 0 6px 0;
    padding-bottom: 3px;
    border-bottom: 1px solid #dfe4e1;
    font-size: 13pt;
    color: #065f46;
}
h3 {
    margin: 11px 0 4px 0;
    font-size: 10.5pt;
    color: #0f1916;
}
p { margin: 0 0 7px 0; }
ul, ol { margin: 4px 0 9px 18px; padding: 0; }
li { margin-bottom: 3px; }
table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 12px 0;
    font-size: 8.5pt;
}
th {
    text-align: left;
    padding: 5px 7px;
    background-color: #0f1916;
    color: #ffffff;
    font-weight: bold;
    border: 1px solid #0f1916;
}
td {
    padding: 5px 7px;
    border: 1px solid #dfe4e1;
    vertical-align: top;
}
tr.even td { background-color: #edf5f1; }
code {
    font-family: monospace;
    font-size: 8.5pt;
    background-color: #f2f5f3;
    color: #065f46;
}
pre {
    background-color: #0f1916;
    color: #edf5f1;
    padding: 8px 10px;
    font-family: monospace;
    font-size: 7.8pt;
    margin: 6px 0 10px 0;
}
blockquote {
    margin: 8px 0;
    padding: 6px 10px;
    border-left: 3px solid #047857;
    background-color: #edf5f1;
    color: #0f1916;
}
hr { border: 0; border-top: 1px solid #dfe4e1; margin: 12px 0; }
"""


def md_inline_to_html(text: str) -> str:
    escaped = html.escape(text, quote=False)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", escaped)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", escaped)
    return escaped


def md_to_html_body(markdown: str) -> str:
    markdown = build_docx.strip_verification_notes(markdown)
    lines = markdown.splitlines()
    out: list[str] = []
    i = 0
    in_code = False
    code_buf: list[str] = []
    first_h1_skipped = False

    def flush_list(tag: str, items: list[str]) -> None:
        out.append(f"<{tag}>")
        for it in items:
            out.append(f"<li>{md_inline_to_html(it)}</li>")
        out.append(f"</{tag}>")

    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if s.startswith("```"):
            if in_code:
                out.append("<pre>" + html.escape("\n".join(code_buf)) + "</pre>")
                code_buf = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code_buf.append(raw)
            i += 1
            continue
        if not s:
            i += 1
            continue
        if s.startswith("# ") and not first_h1_skipped:
            first_h1_skipped = True
            i += 1
            continue
        if s in ("---", "***"):
            out.append("<hr>")
            i += 1
            continue
        if s.startswith("### "):
            out.append(f"<h3>{md_inline_to_html(s[4:])}</h3>")
            i += 1
            continue
        if s.startswith("## "):
            out.append(f"<h2>{md_inline_to_html(s[3:])}</h2>")
            i += 1
            continue
        if s.startswith("# "):
            out.append(f"<h2>{md_inline_to_html(s[2:])}</h2>")
            i += 1
            continue
        if s.startswith(">"):
            bq: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote>{md_inline_to_html(' '.join(bq))}</blockquote>")
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?$", lines[i + 1].strip()):
            hdr = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append((row + [""] * len(hdr))[: len(hdr)])
                i += 1
            out.append("<table><tr>" + "".join(f"<th>{md_inline_to_html(h)}</th>" for h in hdr) + "</tr>")
            for idx, r in enumerate(rows):
                cls = ' class="even"' if idx % 2 == 1 else ""
                out.append(f"<tr{cls}>" + "".join(f"<td>{md_inline_to_html(c)}</td>" for c in r) + "</tr>")
            out.append("</table>")
            continue
        if s.startswith(("- ", "* ")):
            items: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(("- ", "* ")):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            flush_list("ul", items)
            continue
        if re.match(r"^\d+\.\s", s):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            flush_list("ol", items)
            continue
        para_lines = [s]
        i += 1
        while i < len(lines):
            nx = lines[i].strip()
            if not nx or nx.startswith(("#", "|", "- ", "* ", ">", "```", "---")) or re.match(r"^\d+\.\s", nx):
                break
            para_lines.append(nx)
            i += 1
        out.append(f"<p>{md_inline_to_html(' '.join(para_lines))}</p>")

    return "\n".join(out)


def docx_to_html_body(docx_path: Path) -> str:
    doc = DocxReader(str(docx_path))
    out: list[str] = []
    for p in doc.paragraphs:
        txt = p.text.strip()
        if not txt:
            continue
        style_name = (p.style.name if p.style else "").lower()
        if "heading 1" in style_name:
            out.append(f"<h2>{html.escape(txt)}</h2>")
        elif "heading 2" in style_name or "heading 3" in style_name:
            out.append(f"<h3>{html.escape(txt)}</h3>")
        else:
            out.append(f"<p>{html.escape(txt)}</p>")
    for tbl in doc.tables:
        if not tbl.rows:
            continue
        out.append("<table><tr>" + "".join(f"<th>{html.escape(c.text.strip())}</th>" for c in tbl.rows[0].cells) + "</tr>")
        for idx, row in enumerate(tbl.rows[1:]):
            cls = ' class="even"' if idx % 2 == 1 else ""
            out.append(f"<tr{cls}>" + "".join(f"<td>{html.escape(c.text.strip())}</td>" for c in row.cells) + "</tr>")
        out.append("</table>")
    return "\n".join(out)


def render_a4_pdf(title: str, subtitle: str, body_html: str, out_pdf: Path) -> None:
    full_html = (
        f'<div class="cover-band">'
        f'<div class="cover-kicker">EMPLOWISE LIVING DOCUMENTATION · 2026</div>'
        f'<h1>{html.escape(title)}</h1>'
        f'<p class="cover-sub">{html.escape(subtitle)}</p>'
        f'</div>{body_html}'
    )
    story = pymupdf.Story(html=full_html, user_css=DOC_CSS)
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (44, 52, -44, -48)
    raw_pdf = Path(tempfile.gettempdir()) / f"emplowise_{out_pdf.stem}.tmp.pdf"
    writer = pymupdf.DocumentWriter(str(raw_pdf))
    more = True
    while more:
        dev = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()
    del writer

    # Stamp consistent running header/footer page numbers across every A4 page.
    doc = pymupdf.open(str(raw_pdf))
    total = len(doc)
    for idx, page in enumerate(doc, start=1):
        w, h = page.rect.width, page.rect.height
        page.insert_text((44, 28), f"Emplowise HR Services  |  {title}", fontsize=7.5, color=(0.3, 0.34, 0.33))
        page.insert_text((44, h - 22), "Living document — subject to updates in /documents/", fontsize=7.5, color=(0.3, 0.34, 0.33))
        page.insert_text((w - 86, h - 22), f"Page {idx} of {total}", fontsize=7.5, color=(0.02, 0.37, 0.27))
    doc.save(str(out_pdf), garbage=4, deflate=True)
    doc.close()
    try:
        raw_pdf.unlink(missing_ok=True)
    except OSError:
        pass


def render_pitch_deck_pdf(md_path: Path, out_pdf: Path) -> None:
    md = md_path.read_text(encoding="utf-8")
    sections = re.split(r"^## Slide (\d{2}): (.*)$", md, flags=re.MULTILINE)
    palettes = [
        ((0.06, 0.10, 0.09), (1.0, 1.0, 1.0), (0.43, 0.91, 0.72), (0.10, 0.15, 0.13)),  # Obsidian
        ((1.00, 1.00, 1.00), (0.06, 0.10, 0.09), (0.02, 0.37, 0.27), (0.93, 0.96, 0.95)),  # White
        ((0.93, 0.96, 0.95), (0.06, 0.10, 0.09), (0.02, 0.37, 0.27), (1.00, 1.00, 1.00)),  # Sage Mist
        ((1.00, 1.00, 1.00), (0.06, 0.10, 0.09), (0.02, 0.37, 0.27), (0.93, 0.96, 0.95)),  # White
        ((0.06, 0.10, 0.09), (1.0, 1.0, 1.0), (0.43, 0.91, 0.72), (0.10, 0.15, 0.13)),  # Obsidian
        ((0.93, 0.96, 0.95), (0.06, 0.10, 0.09), (0.02, 0.37, 0.27), (1.00, 1.00, 1.00)),  # Sage Mist
        ((0.02, 0.37, 0.27), (1.0, 1.0, 1.0), (0.65, 0.95, 0.82), (0.04, 0.45, 0.34)),  # Forest Emerald
    ]

    doc = pymupdf.open()
    for idx, i in enumerate(range(1, len(sections), 3)):
        num = sections[i]
        body = sections[i + 2]
        m_head = re.search(r"Headline:\s*\*(.+?)\*", body)
        headline = m_head.group(1).strip() if m_head else sections[i + 1].strip()
        bullets = re.findall(r"^- \*\*(.+?)\*\*\s*(.+)$", body, flags=re.MULTILINE)
        bg, fg, accent, card_bg = palettes[idx % len(palettes)]

        page = doc.new_page(width=960, height=540)
        page.draw_rect(page.rect, color=bg, fill=bg)
        page.insert_text((56, 50), "EMPLOWISE  |  PITCH DECK 2026", fontsize=10, color=accent)
        page.insert_text((870, 50), f"{num} / 07", fontsize=10, color=fg)
        page.insert_textbox(pymupdf.Rect(56, 86, 904, 175), headline, fontsize=28, color=fg, fontname="helv")

        cols = 2
        cw = (960 - 112 - 22) / cols
        ch = 140
        for b_idx, (label, text) in enumerate(bullets[:4]):
            r = b_idx // cols
            c = b_idx % cols
            x0 = 56 + c * (cw + 22)
            y0 = 195 + r * (ch + 20)
            fill = card_bg if b_idx % 2 == 0 else bg
            rect = pymupdf.Rect(x0, y0, x0 + cw, y0 + ch)
            page.draw_rect(rect, color=accent, fill=fill, width=1.0)
            page.insert_text((x0 + 18, y0 + 28), label.rstrip(".").upper(), fontsize=9.5, color=accent, fontname="helv")
            page.insert_textbox(pymupdf.Rect(x0 + 18, y0 + 42, x0 + cw - 16, y0 + ch - 12), text, fontsize=12.5, color=fg, fontname="helv")

    doc.save(str(out_pdf), garbage=4, deflate=True)
    doc.close()


def build_docx_from_md(md_path: Path, out_docx: Path, title: str, subtitle: str) -> None:
    markdown = build_docx.strip_verification_notes(md_path.read_text(encoding="utf-8"))
    doc = build_docx.base_document()
    doc.core_properties.title = f"Emplowise {title}"
    doc.core_properties.subject = subtitle
    doc.core_properties.author = "Emplowise HR Services"
    build_docx.add_cover(doc, title, subtitle, md_path.name)
    build_docx.add_header_footer(doc, title)
    build_docx.render_markdown(doc, markdown)
    doc.save(out_docx)


def main() -> int:
    OUT_DOCX.mkdir(parents=True, exist_ok=True)
    OUT_PDF.mkdir(parents=True, exist_ok=True)
    OUT_PPTX.mkdir(parents=True, exist_ok=True)

    # Copy all verified DOCX & PPTX files from public/downloads/ (preserving 337 KB visual Brand Kit DOCX).
    for path in sorted(DOWNLOADS.glob("*.docx")):
        shutil.copy2(path, OUT_DOCX / path.name)
    pptx_src = DOWNLOADS / "Emplowise-Pitch-Deck-2026.pptx"
    if pptx_src.is_file():
        shutil.copy2(pptx_src, OUT_PPTX / pptx_src.name)

    # Core brand-kit PDFs (rendered straight from docs/brand-kit/*.md).
    for src, docx_name, title, subtitle in build_docx.DOCUMENTS:
        stem = docx_name.removesuffix(".docx")
        md_file = BRAND_DIR / src
        render_a4_pdf(title, subtitle, md_to_html_body(md_file.read_text(encoding="utf-8")), OUT_PDF / f"{stem}.pdf")

    # EmploStart Prompt Library PDF (converted directly from verified DOCX).
    prompt_docx = DOWNLOADS / "Emplowise-Start-Prompt-Library-2026.docx"
    if prompt_docx.is_file():
        render_a4_pdf(
            "EmploStart Prompt Library 2026",
            "Fourteen evidence-led career prompts for EmploStart",
            docx_to_html_body(prompt_docx),
            OUT_PDF / "Emplowise-Start-Prompt-Library-2026.pdf",
        )

    # Pitch Deck DOCX + 16:9 Landscape Slide PDF.
    for src, stem, title, subtitle in EXTRA_BRAND_DOCS:
        md_file = BRAND_DIR / src
        build_docx_from_md(md_file, OUT_DOCX / f"{stem}.docx", title, subtitle)
        render_pitch_deck_pdf(md_file, OUT_PDF / f"{stem}.pdf")

    # All strategic, product & technical docs/*.md -> DOCX + PDF.
    for src, stem, title, subtitle in STRATEGIC_DOCS:
        md_file = DOCS_DIR / src
        if not md_file.is_file():
            continue
        build_docx_from_md(md_file, OUT_DOCX / f"{stem}.docx", title, subtitle)
        render_a4_pdf(title, subtitle, md_to_html_body(md_file.read_text(encoding="utf-8")), OUT_PDF / f"{stem}.pdf")

    # Index README inside documents/
    readme_lines = [
        "# Emplowise Documents Repository Index",
        "",
        "> **Living Documents Notice:** All documents here are living specifications and are **subject to change** as packages, workflows, AI modules, and case benchmarks evolve. Regenerate all formats anytime with:",
        "> ```bash",
        "> python tools/brand-kit/build-all-docs.py",
        "> ```",
        "",
        "| Document | DOCX Format | PDF Format |",
        "| :--- | :--- | :--- |",
    ]
    for pdf_path in sorted(OUT_PDF.glob("*.pdf")):
        stem = pdf_path.stem
        docx_rel = f"docx/{stem}.docx"
        pdf_rel = f"pdf/{stem}.pdf"
        docx_link = f"[{stem}.docx]({docx_rel})" if (OUT_DOCX / f"{stem}.docx").is_file() else "-"
        readme_lines.append(f"| {stem} | {docx_link} | [{stem}.pdf]({pdf_rel}) |")
    if (OUT_PPTX / "Emplowise-Pitch-Deck-2026.pptx").is_file():
        readme_lines.extend([
            "",
            "## Presentation Deck (.pptx)",
            "- [Emplowise-Pitch-Deck-2026.pptx](pptx/Emplowise-Pitch-Deck-2026.pptx) (7-slide PowerPoint matching PDF slide layout)",
        ])
    (OUT_DOCS / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8", newline="\n")

    print(f"Generated {len(list(OUT_DOCX.glob('*.docx')))} DOCX, {len(list(OUT_PDF.glob('*.pdf')))} PDF, {len(list(OUT_PPTX.glob('*.pptx')))} PPTX in {OUT_DOCS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
