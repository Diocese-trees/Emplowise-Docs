# Emplowise Brand Kit 2026

> **Logo, colour, typography and surface rules** · *Emplowise HR Services · 2026 brand system · Source: `docs/brand-kit/BRAND_KIT.md`*
>
> The Emplowise brand system as it should be built, held up against the system as it is built today—covering both Emplowise and its career readiness toolkit EmploStart. Where the live stylesheets drift from the specification, the difference is named in section 04 rather than smoothed over. Hex values are lowercase in CSS and uppercase in print specifications; they are the same colours. All taglines are retired from lockups and templates.


## 01 Brand Essence

Philosophy. Empower people. Simplify work. Build momentum.
Essence. Senior HR, without the senior hire. Emplowise is a remote HR team for startups and SMEs in Pakistan, sold as a monthly retainer rather than a software licence. The brand's job is to make an intangible service feel structured: named owners, written scope, published prices, predictable cadence.
Personality. Calm, exact, accountable. It explains rather than impresses. It would rather say "confirmed in writing after your Free HR Audit" than invent a number. It never sounds like a consultancy pitching transformation, and it never sounds like a job board chasing clicks.
Two audiences, one system. B2B buyers (founders and SME owners) are primary. Career pivoters and early career candidates using EmploStart are secondary. EmploStart sits under Emplowise's visual architecture so candidate tools carry institutional credibility without diluting B2B authority. A buyer page ends in an audit booking. A tool page ends in using a tool.
What the brand refuses. Taglines attached to logo lockups, cyan-mint AI template backgrounds, neon glows, gradient washes used as decoration, blurred drop shadows, invented client logos, fake dashboards, stock photography of handshakes, and any claim with no evidence behind it.

## 02 The Logo

Approved Emplowise and EmploStart lockups implemented both with icons and without icons (wordmark-only). All taglines and sub-descriptors are removed across every logo placement.

| Lockup & Ground | With Icon | Without Icon (Wordmark Only) |
| --- | --- | --- |
| Emplowise — Horizontal (Gallery White Ground) | `emplowise-horiz.svg` | `emplowise-wordmark.svg` |
| Emplowise — Horizontal (Authority Navy Reverse) | `emplowise-reverse.svg` | `emplowise-wordmark-reverse.svg` |
| Emplowise — Stacked (Warm Alabaster Ground) | `emplowise-stacked.svg` | `emplowise-wordmark.svg` |
| EmploStart — Horizontal (Sage Mist Ground) | `emplostart-horiz.svg` | `emplostart-wordmark.svg` |
| EmploStart — Horizontal (Authority Navy Reverse) | `emplostart-horiz.svg` (reverse) | `emplostart-wordmark-reverse.svg` |
| EmploStart Stacked & Standalone Isometric Icon | `emplostart-stacked.svg` | `logo-mark.svg` |


| Lockup | Use | Files in public/img/ |
| --- | --- | --- |
| Emplowise with icon (horizontal) | Primary site header, DOCX running headers, email signatures on Gallery White or Warm Alabaster | emplowise-horiz.svg, emplowise-horiz-375.webp, emplowise-horiz-250.webp |
| Emplowise with icon (stacked) | Document covers, proposals, pitch deck title slides, LinkedIn profile cards | emplowise-stacked.svg, emplowise-stacked-400.webp |
| Emplowise without icon (wordmark) | Compact navigation bars, co-branded footers, secondary print stamps where the icon appears separately | emplowise-wordmark.svg, emplowise-wordmark-250.webp |
| Emplowise reverse (with & without icon) | Authority Navy, Midnight Ink, or Forest Emerald grounds and dark-mode footer | emplowise-reverse.svg, emplowise-wordmark-reverse.svg |
| EmploStart with icon (horizontal & stacked) | Tool headers on /emplostart, candidate feedback PDFs, university workshop decks on Sage Mist or White | emplostart-horiz.svg, emplostart-stacked.svg |
| EmploStart without icon (wordmark) | Inline product headers, compact mobile toolbars, dark-mode tool navigation | emplostart-wordmark.svg, emplostart-wordmark-reverse.svg |
| Standalone icon | Favicon, browser tabs, mobile headers below 110 px, social avatars | logo-mark.svg, logo-mark-reverse.svg, favicon.ico |

Construction: an isometric, layered "E" built from three stacked planes in Authority Navy (#081B3E) on light grounds—or Pure White (#FFFFFF) on dark grounds—anchored by a Signal Emerald (#047857) triangular wedge at the bottom-left base. The mark pairs with geometric uppercase EMPLOWISE or EMPLOSTART wordmarks without taglines. Both with-icon lockups and wordmark-only (without-icon) lockups are approved for their designated placements.
Vector masters. All Emplowise and EmploStart lockups (with icon, without icon, reverse, and standalone mark) must be exported as outlined .svg masters in public/img/ alongside WebP fallbacks so print and high-DPI screens scale cleanly.
Do not. Attach any tagline to a logo lockup, recolour the Signal Emerald wedge to cyan, add a gradient to the mark or wordmark, outline the letters, place the logo on a busy photo, crop it, rotate it, add a drop shadow, or use the reverse lockup on a light ground.

## 03 Space and Use

Clear space. X equals the cap height of the wordmark EMPLOWISE or EMPLOSTART. Keep X of empty space on all four sides of any lockup (with or without icon). Nothing enters that zone: no type, no rules, no image edge, no button border.
Minimum size. 24 mm wide in print and 110 px wide on screen for horizontal lockups with icon. 18 mm wide in print and 84 px wide on screen for wordmark-only (without icon) lockups. Below 84 px, use the standalone isometric icon instead.
Placement. Top left in the site header and top right or top left in documents, centred on cover pages where the cover is otherwise empty. Never bottom right, never over a gradient, never inside a rounded card that crops the mark.
Contrast. Primary dark-ink lockups on Gallery White (#FFFFFF), Warm Alabaster (#FAF9F6), Warm Stone (#F2EFE9), or Sage Mist (#EDF5F1). Reverse white-ink lockups on Authority Navy (#081B3E), Midnight Ink (#050F26), or Forest Emerald (#065F46). On photography, use a solid Authority Navy plate behind the reverse lockup rather than a scrim.
Co-branding. A partner mark sits at the same optical height, separated by 2X, with Emplowise first unless a signed agreement says otherwise. When pairing Emplowise and EmploStart on institutional pages, separate the wordmarks with a 1 px Hairline Sand (#E2DFD7) vertical rule.

## 04 Colour System

Twelve approved editorial swatches. Sterile blue-grey whites and cyan/aqua SaaS accents are retired in favour of tactile warm paper grounds, Authority Navy, and Forest Emerald. CMYK values are the print specification; always proof a print run.

| Swatch | HEX | RGB | CMYK | Role |
| --- | --- | --- | --- | --- |
| Gallery White | #FFFFFF | 255, 255, 255 | 0, 0, 0, 0 | Primary high-contrast document page, cards, reverse type on dark |
| Warm Alabaster | #FAF9F6 | 250, 249, 246 | 2, 2, 3, 0 | Primary web canvas and cover paper ground (replaces #F7F7F7) |
| Warm Stone | #F2EFE9 | 242, 239, 233 | 5, 5, 8, 0 | Table banding, sidebar panels, audit callouts (replaces #F0F9F9) |
| Hairline Sand | #E2DFD7 | 226, 223, 215 | 11, 11, 15, 0 | 1 px structural borders, table gridlines, rules (replaces #E4EAF1) |
| Authority Navy | #081B3E | 8, 27, 62 | 87, 56, 0, 76 | Primary logo mark, headings, primary dark buttons, reverse hero ground |
| Midnight Ink | #050F26 | 5, 15, 38 | 92, 68, 0, 85 | Screen-only dark mode canvas (formalises live --navy-900 token) |
| Charcoal Ink | #1C2434 | 28, 36, 52 | 52, 36, 0, 79 | Body text on light grounds (warmer and deeper than #1E293B) |
| Muted Graphite | #525B6C | 82, 91, 108 | 24, 16, 0, 58 | Secondary metadata, captions, running headers, disabled states |
| Forest Emerald | #065F46 | 6, 95, 70 | 94, 0, 26, 63 | Primary green button fill with #FFFFFF text, deep reverse ground |
| Signal Emerald | #047857 | 4, 120, 87 | 97, 0, 28, 53 | Logo base wedge, focus rings, active rules, EmploStart accents |
| Sage Mist | #EDF5F1 | 237, 245, 241 | 3, 0, 2, 4 | EmploStart surface tint, positive audit badges, dark-mode link text |
| Warm Ochre | #92400E | 146, 64, 14 | 0, 56, 90, 43 | Semantic audit warning and internal verification gate state |

Proportion
Roughly 72 percent warm light ground (Warm Alabaster, Gallery White, Warm Stone), 20 percent Authority Navy ground, and 8 percent Forest and Signal Emerald. Accent colour marks action or emphasis; it never fills a large background on a light page.
WCAG pairings
Measured with the WCAG 2.1 relative-luminance formula. "AA body" needs 4.5:1; "AAA body" needs 7:1; large text and non-text UI need 3:1.

| Foreground | Background | Ratio | Verdict |
| --- | --- | --- | --- |
| Authority Navy #081B3E | Gallery White #FFFFFF | 16.98:1 | AA body, AAA |
| Authority Navy #081B3E | Warm Alabaster #FAF9F6 | 16.12:1 | AA body, AAA |
| Authority Navy #081B3E | Warm Stone #F2EFE9 | 14.85:1 | AA body, AAA |
| Charcoal Ink #1C2434 | Warm Alabaster #FAF9F6 | 14.48:1 | AA body, AAA |
| Pure White #FFFFFF | Authority Navy #081B3E | 16.98:1 | AA body, AAA |
| Pure White #FFFFFF | Forest Emerald #065F46 | 7.48:1 | AA body, AAA (Primary green CTA) |
| Forest Emerald #065F46 | Gallery White #FFFFFF | 7.48:1 | AA body, AAA |
| Signal Emerald #047857 | Gallery White #FFFFFF | 5.36:1 | AA body and UI |
| Signal Emerald #047857 | Sage Mist #EDF5F1 | 4.89:1 | AA body and UI (EmploStart) |
| Sage Mist #EDF5F1 | Authority Navy #081B3E | 15.10:1 | AA body, AAA (Dark-mode links) |
| Muted Graphite #525B6C | Warm Alabaster #FAF9F6 | 6.45:1 | AA body |

The practical rule: solid Forest Emerald #065F46 replaces the retired cyan-teal gradient on primary green buttons, raising white button text contrast from 1.8:1 at the old cyan edge to 7.48:1 (WCAG AAA) across the entire button face.
CSS token reconciliation
public/css/tokens.css is the implementation. The table below reconciles the live stylesheet with the revised editorial system.

| Spec | Token | Status |
| --- | --- | --- |
| Gallery White #FFFFFF | --bg-surface: #ffffff | Updated. Replaces --white as card and sheet surface. |
| Warm Alabaster #FAF9F6 | --bg-page: #faf9f6 | Updated. Replaces --offwhite: #f7f7f7 as primary page ground. |
| Warm Stone #F2EFE9 | --bg-subtle: #f2efe9 | Updated. Replaces --ice: #f0f9f9 for table banding and callouts. |
| Hairline Sand #E2DFD7 | --border-hairline: #e2dfd7 | Updated. Replaces cool #e4eaf1 1 px borders. |
| Authority Navy #081B3E | --navy: #081b3e | Exact. |
| Midnight Ink #050F26 | --navy-900: #050f26 | Formalised. Screen-only dark mode canvas. |
| Charcoal Ink #1C2434 | --ink-body: #1c2434 | Reconciled. Closes drift between spec #1e293b and live #16233c. |
| Forest Emerald #065F46 | --emerald-forest: #065f46 | Updated. Replaces --teal-deep: #0f766e for AAA button fills. |
| Signal Emerald #047857 | --emerald-signal: #047857 | Updated. Matches logo base wedge; replaces --teal: #0d9488. |
| Sage Mist #EDF5F1 | --sage-mist: #edf5f1 | Updated. Replaces --aqua: #5eead4 and neon EmploStart accents. |
| Retired vibe-coded tokens | --cyan, --indigo, --violet, --magenta, --grad-teal, --glow-aqua | Removed. Eliminates multi-stop gradients, glows, and off-brand hues. |


## 05 Typography

Two primary open-source families (SIL OFL), both self-hosted as Latin .woff2 subsets across Emplowise and EmploStart to eliminate Montserrat's wide horizontal bloat and match the geometric stroke rhythm of the updated wordmarks.

| Role | Family (Default Open-Source) | Weights | Files & Commercial Alternatives |
| --- | --- | --- | --- |
| Display and headings | Outfit (SIL OFL) | 600, 700 | public/fonts/outfit-latin.woff2 (Alt OFL: Jost, Space Grotesk; Paid: Graphik, Founders Grotesk) |
| Body, tables and UI | Plus Jakarta Sans (SIL OFL) | 400, 500, 600 | public/fonts/jakarta-latin.woff2 (Alt OFL: Inter, IBM Plex Sans; Paid: Graphik, Apercu) |

Both faces are declared in public/css/fonts.css with font-display: swap, a unicode-range limited to Latin, and no third-party origin, keeping font-src 'self' intact.
Fallbacks. Outfit falls back to Plus Jakarta Sans, Helvetica Neue, Arial, sans-serif. Plus Jakarta Sans falls back to Segoe UI, system-ui, -apple-system, sans-serif. Office documents fall back to Calibri and Arial when custom fonts are not installed locally.
Tracking. Headings use tight tracking (-0.015em to -0.025em at large sizes). Body text uses normal tracking. Never letter-space body copy to fill a line, and never set a paragraph in Outfit.
Office installation. Install Outfit (600, 700) and Plus Jakarta Sans (400, 500, 600) from Google Fonts before reviewing a DOCX or PPTX.

## 06 Type Hierarchy

Print and deck sizes in points, web sizes in rem at a 16 px root.

| Level | Print and deck | Web | Weight | Colour |
| --- | --- | --- | --- | --- |
| Cover title | 26 to 30 pt, line 1.08 | n/a | Outfit 700 | Authority Navy, or Pure White on Navy |
| H1 | 18 to 22 pt | clamp(2rem, 4vw, 2.75rem) | Outfit 700, line 1.10 | Authority Navy #081B3E |
| H2 | 13 to 15 pt | clamp(1.45rem, 2.6vw, 1.9rem) | Outfit 600 | Forest Emerald #065F46 or Navy |
| H3 | 11.5 pt | clamp(1.1rem, 1.5vw, 1.25rem) | Outfit 600 | Authority Navy #081B3E |
| H4 | 10.5 pt bold | 1.05rem | Outfit 600 | Authority Navy #081B3E |
| Body | 10.2 pt, line 1.35 | 1rem, line 1.62 | Plus Jakarta Sans 400 | Charcoal Ink #1C2434 |
| Small print | 8.5 pt | 0.85rem | Plus Jakarta Sans 400 | Muted Graphite #525B6C |
| Label and kicker | 8 pt, uppercase, 0.10em tracking | 0.75rem | Plus Jakarta Sans 600 | Signal Emerald #047857 or Forest Emerald |

Alignment: left. No centred paragraphs longer than two lines. No justified text in web or Office output, because justification opens rivers at narrow widths. Hyphenation stays off; the copy is short enough to break naturally.

## 07 On Every Surface

Approved grounds. Four, no others:
1. Warm Alabaster #FAF9F6 and Gallery White #FFFFFF for web pages, documents, and dense reading.
2. Warm Stone #F2EFE9 (or Sage Mist #EDF5F1 on EmploStart) for section alternation, table banding, and callouts.
3. Authority Navy reverse #081B3E for covers, hero panels, and the deck's first slide.
4. Forest Emerald reverse #065F46 for the closing slide and one dark callout per document, never both Authority Navy and Forest Emerald on the same spread.
Web dark surfaces. The site adds a fifth, screen-only ground: Midnight Ink #050F26 canvas with Authority Navy #081B3E cards and #0E2444 elevated surfaces (theme.css). Sage Mist #EDF5F1 becomes the link colour in dark mode (15.10:1 contrast on Authority Navy).
Per surface:

| Surface | Ground | Type | Notes |
| --- | --- | --- | --- |
| Website, light | Warm Alabaster or Gallery White | Authority Navy and Charcoal Ink | 1 px Hairline Sand #E2DFD7 borders, no heavy shadows or gradients |
| Website, dark | Midnight Ink #050F26 | Pure White and Sage Mist | Explicit local variables, never inherited inversion |
| EmploStart portal | Sage Mist #EDF5F1 or Gallery White | Authority Navy and Signal Emerald | EmploStart lockup (with or without icon), zero email wall |
| DOCX | Gallery White with Warm Alabaster banding | Navy H1, Forest Emerald H2 | Tables repeat their header row, rows never split across pages |
| PPTX | Slide-by-slide Navy, Alabaster, Stone, Forest | White or Navy per ground | Native shapes only, no slide screenshots, no taglines on lockups |
| Audit report | Gallery White | Navy headings, Signal Emerald rules | 2 pt rule under the title, gaps listed as a table |
| LinkedIn | Warm Alabaster or Authority Navy | Navy or Pure White | One idea per image, no text smaller than 24 px in a 1080 px frame |
| Email | Gallery White | Navy headings, Charcoal Ink body | Single column, 600 px maximum, no background images |

Print safety. Keep a 12 mm margin on A4, never place type inside 8 mm of the trim, and convert dark grounds to a rich navy rather than a flat 100 K black. Authority Navy #081B3E at 87/56/0/76 is a rich build; ask the printer to confirm total ink coverage.
Motion. Web motion is limited to short opacity and transform transitions (--dur-fast: 0.22s, --dur: 0.42s), all disabled under prefers-reduced-motion: reduce. Documents and decks do not animate.
