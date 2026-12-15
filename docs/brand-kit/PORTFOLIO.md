# Emplowise Portfolio, 2026

> **Verified shipped work across Emplowise and EmploStart** · *Source: `docs/brand-kit/PORTFOLIO.md`*
>
> Proof of work present in the live repositories and verified through automated tests and headless browser checks. No invented client logos, synthetic salaries, or unverified metrics appear here.

## Evidence Policy

Four rules govern every entry:
1. **Repo proof or nothing:** Every listed feature cites the live route, script, or automated test suite that verifies it.
2. **Behaviour over assertion:** Numbers count verifiable artifacts (`18` routes, `57` PHPUnit tests, `88` EmploStart tests) or cited published research studies.
3. **Zero borrowed proof:** Testimonials and case benchmarks stay strictly scoped to verified documentation.
4. **Clear boundaries:** Pre-launch video lessons and mobile native apps remain explicitly labeled (`LOCKED IP · SOON` / `PLANNED`).

## Section A: Shipped Web Platform & Features

| Artifact | Capabilities & Scope | Repo Proof |
| --- | --- | --- |
| **Emplowise Web Platform** (`https://emplowise.vercel.app/`) | 18 public routes (`17` sitemap + pitch deck), 10 permanent redirects, Light/Dark/AMOLED themes, `Outfit` + `Plus Jakarta Sans`, collapsible sidebar, and compact footer | `routes/web.php`, `resources/views/pages/*.blade.php`, `public/css/site.css` |
| **4 HR Service Stacks & Cost Calculator** (`/what-we-do`, `/why-emplowise`) | Plain-language Payroll, Performance Management, Policy & Documentation, and Recruitment horizontal wide cards, detail drawer, interactive `#cost-calculation` & Custom Retainer negotiation slider (`PKR 40,000–120,000`) | `resources/views/pages/what-we-do.blade.php`, `why-emplowise.blade.php`, `public/js/pricing.js` |
| **Roman Architectural Emplobot** (Global Widget) | Stepped `4 px` Roman cornice UI (`340 × 440 px`), `COUNSEL` & `SETTINGS` tabs, 72-node local pillar engine, English & Roman Urdu support, `2–4` line clarity cap, Primary HR Pillar selector, and optional browser-only Free Groq key | `resources/views/partials/chat.blade.php`, `public/css/chat.css`, `public/js/chat.js` |
| **EmploStart Local Career App** (`https://emplostart.vercel.app/`) | $0 local-first PWA: 4-step skippable guided tour, quick survey, `.docx`/`.pdf`/`.csv` & LinkedIn PDF ingestion, 4-quadrant Profile Dashboard, Career Tools (`Pilot Snapshot`, 6 deterministic engines, 14-prompt compiler), `Helping Hand` Emplobot Alpha, native `Resources` reader, and `Settings` AI Router | `index.html`, `js/app-shell.js`, `js/guided-app.js`, `js/profile-ingestor.js`, `js/ai-router.js` |
| **Leadership & Collaborator Showcase** (`/team`, `/our-partners`, `/partners-wanted`) | Corporate hierarchy map, rotatable `#10/#11/#03/#09` football player cards, and 4-pillar collaborator carousels (`Advegen`, `Arch`, `Ark Media`, target `Softiqo`) | `resources/views/pages/team.blade.php`, `our-partners.blade.php`, `partners-wanted.blade.php` |
| **Local AI Workflows Showcase** (`/what-we-are-building`) | Five local AI-supported workflows engineered for SME operations (`Attendance Bot`, `Image Check-In Bot`, `Sales Performance Dashboard`, `Sales Tracker`, `Interview Tracker Bot`) | `resources/views/pages/what-we-are-building.blade.php` |

## Section B: Verification & Quality Gates

| Suite / Tool | Scope Verified | Verified Result |
| --- | --- | --- |
| PHPUnit Suite (`CI`) | Routes, 301/308 redirects, static export parity, CSP headers, `VercelConfigTest`, `SiteAndApiTest`, `public/downloads/` integrity | `57 passed (1,000 assertions)` |
| EmploStart Node Test Suite | Brand tokens, copy guardrails, `DOCX`/`PDF`/`CSV` parsers, AES-GCM vault encryption, AI PII masking, strict CSP zero inline style/script across all 5 HTML files | `88 passed (0 failed)` |
| Multi-Viewport Playwright Audit | Android (`360×800`), WebView (`412×915`), Tablet (`768×1024`), Chrome Laptop (`1366×768`), Desktop (`1920×1080`) | `scrollWidth <= innerWidth`, `0` CSP/404 errors |
| Office & PDF Deliverables Gate | 7 `.docx`, 1 `.pptx` (7 slides), and compiled vector `.pdf` files verified for OOXML validity, logos, fonts, and zero leaked markers | `verify_office.py` exits `0` |
