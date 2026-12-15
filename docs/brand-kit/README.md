# Emplowise Brand Kit and Showcase Suite

> **Canonical 2026 specifications and synced Office/PDF deliverables** · *Source: `docs/brand-kit/README.md`*
>
> This folder owns the authoritative Markdown sources for the updated 2026 Emplowise and EmploStart documentation suite. Every build generates clean `.docx`, `.pptx`, and `.pdf` deliverables styled in **Obsidian `#0F1916`**, **Forest Emerald `#065F46`**, **Outfit**, and **Plus Jakarta Sans** with zero taglines on logos and zero internal verification markers in client bodies.

## Deliverables Matrix

| Markdown Source | Generated Export (`exports/` & `public/downloads/`) | Hosted Route | Status |
| --- | --- | --- | --- |
| [`BRAND_KIT.md`](BRAND_KIT.md) | `Emplowise-Brand-Kit-2026.docx` (+ `.pdf`) | `/docs` | Synced 2026 palette, Outfit/Jakarta, Roman Emplobot |
| [`BRANDING_GUIDELINES.md`](BRANDING_GUIDELINES.md) | `Emplowise-Branding-Guidelines-2026.docx` (+ `.pdf`) | `/docs` | Synced copy laws, 4 HR pillars, 5-viewport rules |
| [`COMPANY_PROFILE.md`](COMPANY_PROFILE.md) | `Emplowise-Company-Profile-2026.docx` (+ `.pdf`) | `/what-we-are`, `/docs` | Synced tiers, local AI tools, `#10/#11/#03/#09` squad |
| [`PORTFOLIO.md`](PORTFOLIO.md) | `Emplowise-Portfolio-2026.docx` (+ `.pdf`) | `/what-we-do`, `/docs` | Synced `57` PHPUnit + `88` EmploStart + 5-viewport QA |
| [`WEBSITE_BREAKDOWN.md`](WEBSITE_BREAKDOWN.md) | `Emplowise-Website-Breakdown-2026.docx` (+ `.pdf`) | `/docs` | Synced all 18 live routes + 10 permanent redirects |
| [`TOOL_STACK.md`](TOOL_STACK.md) | `Emplowise-Tool-Stack-2026.docx` (+ `.pdf`) | `/docs` | Synced Laravel static + EmploStart `$0` local stack |
| [`EMPLOWISE_START_14_PROMPT_LIBRARY.md`](EMPLOWISE_START_14_PROMPT_LIBRARY.md) | `Emplowise-Start-Prompt-Library-2026.docx` (+ `.pdf`) | `/docs` | Synced simplified `EMPLOWISE` + `START` 14 prompts |
| [`PITCH_DECK.md`](PITCH_DECK.md) | `Emplowise-Pitch-Deck-2026.pptx` (+ `16:9` `.pdf`) | `/pitch-deck` | Synced 7 slides on `01 / 07` .. `07 / 07` grid |

## Rebuilding Office & PDF Deliverables

```bash
python generators/build_docx.py
python generators/build_pptx.py
python generators/verify_office.py
python generators/build_all_docs.py
python scripts/check_tokens.py
python scripts/check_links.py
```

`generators/verify_office.py` validates every `.docx` and `.pptx` in `exports/` against the `< 500 KB` ceiling, embedded logo requirements, Heading/Table counts, 7-slide deck margins, and zero raw Markdown or `[To Verify]` leakage.

## Typography Setup for Offline Office Review

1. Install **Outfit** (`600`, `700`) and **Plus Jakarta Sans** (`400`, `500`, `600`) from Google Fonts or `brand-tokens/assets/fonts/` (`outfit-latin.woff2` and `jakarta-fdb05bf0-latin.woff2`) before editing `.docx` or `.pptx` files locally.
