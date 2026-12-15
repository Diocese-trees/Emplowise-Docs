# Emplowise Brand Kit 2026

> **Logo, colour, typography and surface rules** · *Emplowise HR Services · 2026 brand system · Source: `docs/brand-kit/BRAND_KIT.md`*
>
> The canonical 2026 Emplowise brand specification covering both **Emplowise** (B2B HR outsourcing platform) and **EmploStart** (free local-first career readiness workspace). Hex values match `public/css/tokens.css` across Light, Obsidian Dark, and True AMOLED themes. All taglines are retired from every logo lockup and template.

## 01 Brand Essence

Philosophy. Empower people. Simplify work. Build momentum.
Essence. Senior HR, without the senior hire. Emplowise is a remote HR department for startups and SMEs, sold as a published monthly retainer across four named HR pillars: **Payroll**, **Performance Management**, **Policy & Documentation**, and **Recruitment**.
Personality. Calm, exact, accountable. Copy explains the operational mechanism in plain corporate language rather than consultancy jargon.
Two audiences, one system. Founders and SME leaders on Emplowise (`https://emplowise.vercel.app/`) are primary; career candidates using EmploStart (`https://emplostart.vercel.app/`) are secondary. Both platforms share the same Obsidian, Paper Canvas, and Forest Emerald token system so institutional credibility carries straight into career tools.
What the brand refuses. Taglines attached to logo lockups, cobalt navy washes, neon cyan glows, decorative gradients, drop shadows, em dashes, exclamation marks, banned buzzwords, and unverified metrics.

## 02 The Logo

Approved Emplowise and EmploStart lockups ship in both **with-icon** and **wordmark-only (without-icon)** variants. Every placement excludes sub-descriptors and taglines.

| Lockup & Ground | With Icon | Without Icon (Wordmark Only) |
| --- | --- | --- |
| Emplowise Horizontal (Paper Canvas / White) | `emplowise-horiz.svg` | `emplowise-wordmark.svg` |
| Emplowise Horizontal (Obsidian / Emerald Reverse) | `emplowise-reverse.svg` | `emplowise-wordmark-reverse.svg` |
| Emplowise Stacked (Paper Canvas) | `emplowise-stacked.svg` | `emplowise-wordmark.svg` |
| EmploStart Horizontal (Sage Mist / White) | `emplostart-horiz.svg` | `emplostart-wordmark.svg` |
| EmploStart Horizontal (Obsidian Reverse) | `emplostart-reverse.svg` | `emplostart-wordmark-reverse.svg` |
| Standalone Isometric Icon | `logo-mark.svg` | `logo-mark-reverse.svg` |

Construction. An isometric layered "E" built from three stacked planes in deep charcoal `#0F1916` on light grounds (or `#FFFFFF` on dark grounds), anchored by a Signal Emerald `#047857` triangular wedge at the bottom-left base. It pairs with geometric uppercase **EMPLOWISE** or **EMPLOSTART** wordmarks with zero taglines.

## 03 Space, Protection & Lockups

Clear space. Keep `X` (equal to the cap height of **EMPLOWISE** / **EMPLOSTART**) clear on all four sides of any lockup. No text, hairline, card edge, or button border enters that zone.
Minimum size. `24 mm` wide in print (`110 px` on screen) for horizontal with-icon lockups; `18 mm` (`84 px`) for wordmark-only lockups. Below `84 px` (such as favicons or compact headers), render the standalone isometric hexagon mark.
Polarity contrast. Dark-ink lockups sit strictly on Paper Canvas `#FAFAF8`, Gallery White `#FFFFFF`, Cool Mist `#F2F5F3`, or Sage Mist `#EDF5F1`. Reverse white-ink lockups sit strictly on Obsidian `#0F1916` / `#090E0C`, True AMOLED `#000000`, or Forest Emerald `#065F46`.

## 04 2026 Color System & Polarity Matrix

All websites, PDFs, Office documents, and Roman Emplobot interfaces consume these locked surface and accent tokens:

| Token Role | Swatch Name | HEX | Usage Across Surfaces |
| --- | --- | --- | --- |
| Primary Light Ground | Paper Canvas | `#FAFAF8` | Light-mode web canvas, PDF ground, Emplobot Counsel light sheet |
| Elevated Card Surface | Gallery White | `#FFFFFF` | Elevated cards, inputs, clean table grounds, DOCX base sheets |
| Secondary Tonal Fill | Cool Mist | `#F2F5F3` | Alternating section bands, table header rows, subtle containers |
| Product Accent Surface | Sage Mist | `#EDF5F1` | EmploStart active tints, verification badges, callout boxes |
| Primary Ink & Dark Base | Obsidian Charcoal | `#0F1916` | Light-mode display type, dark-mode cards, DOCX headings |
| Dark Canvas & Cornice | Deep Obsidian | `#090E0C` | Obsidian dark mode canvas, Emplobot Roman cornice header & launcher |
| AMOLED Surface | True AMOLED | `#000000` | User-selectable true black mode on both Emplowise and EmploStart |
| Primary Brand Action | Forest Emerald | `#065F46` | Primary CTAs (`7.48:1` white text contrast), active underlines, Roman border rules |
| Signal & Wedge Accent | Signal Emerald | `#047857` | Logo wedge, active tabs, progress bars (`5.36:1` on White) |
| Dark-Mode Emerald Highlight | Emerald Glow | `#34D399` | Active dark/AMOLED focus rings, active tab text, tour cursor ring |
| Body Copy Ink | Charcoal Slate | `#1B2220` | Body paragraphs and table cells on light grounds |
| Hairline Border | Soft Mineral Line | `#DFE4E1` | Subtle `1 px` separation without heavy boxes or shadows |

WCAG AA & AAA Verification (`2026` Calculated Ratios):

| Pairing | Ratio | Compliance Level |
| --- | --- | --- |
| `#0F1916` Obsidian on `#FFFFFF` Gallery White | `17.56:1` | AAA Body & Display |
| `#0F1916` Obsidian on `#FAFAF8` Paper Canvas | `16.82:1` | AAA Body & Display |
| `#FFFFFF` White on `#090E0C` Deep Obsidian | `19.24:1` | AAA Cornice & Dark Header |
| `#FFFFFF` White on `#065F46` Forest Emerald | `7.48:1` | AAA Primary Button |
| `#34D399` Emerald Glow on `#000000` AMOLED | `11.16:1` | AAA Dark Interactive Text |
| `#1B2220` Charcoal Slate on `#FAFAF8` Paper Canvas | `15.14:1` | AAA Body Copy |

## 05 Typography System

Two open-source Latin families (`SIL OFL`), self-hosted locally in `.woff2` format to preserve strict `font-src 'self'` CSP with zero external font requests.

| Role | Font Family | Weights | Asset Files |
| --- | --- | --- | --- |
| Display & Headings | Outfit | `600`, `700`, `800` | `outfit-latin.woff2` |
| Body, Tables & UI Controls | Plus Jakarta Sans | `400`, `500`, `600` | `jakarta-fdb05bf0-latin.woff2` |
| Monospace Labels & Kicker Tags | System UI Monospace | `700` | `ui-monospace`, `Cascadia Code`, `Consolas` |

## 06 Zero-Line Architecture & Roman Emplobot Aesthetic

Surface separation relies on alternating flat tonal grounds (`#FAFAF8` vs `#F2F5F3`), generous spacing, and crisp typography rather than decorative `<hr>` dividers, heavy shadows, or multi-stop gradients.

Inside the global **Emplobot** assistant (`340 × 440 px` desktop, `100vw - 24px` mobile clamp):
- **Roman Cornice Architecture:** `#090E0C` Obsidian header anchored by a `2 px` `#065F46` emerald base border, stepped `4 px` architectural corners, and subtle fluted `3 px` emerald inset side pilasters.
- **Flagship Launcher Hook:** High-contrast `#090E0C` trigger button with `#15986C` border, hexagonal Emplowise mark, and uppercase `ASK EMPLOBOT` label positioned to clear mobile cookie consent banners.
- **Two-Tab Workspace:** `COUNSEL` tab (2–4 line clarity-enforced replies with inline clickable route links and tiny suggestion chips) and `SETTINGS` tab (AI Engine ON/OFF toggle, Primary HR Pillar Focus selector, Reply Clarity Line selector, and browser-only `sessionStorage` Groq Free API key controls).
