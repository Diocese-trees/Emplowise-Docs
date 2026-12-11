# Emplowise Website — Harsh Audits & Strategic Repackage Plan (2026)

> **Scope:** Full audit of `Emplowise - Main` (Laravel 13 + static export) against the **2026 Brand Kit**, **Branding Guidelines 2026**, and modern web UX, UI, security, and maintainability standards.

---

## 1. Harsh UX Audit

| Severity | Finding | Evidence in Repo | Fix in Repackage |
| :--- | :--- | :--- | :--- |
| **High** | **Non-collapsible desktop rail wastes screen width.** From `1200px+`, `.site-header` locks to a permanent `184px` left column with no collapse/expand control, cramping wide tables, pitch deck slides, and the audit wizard on 1280px–1366px laptops. | `public/css/layout.css` (`@media (min-width: 1200px)`), `partials/header.blade.php` | Implement a **collapsible sidebar** (`236px` expanded ↔ `72px` icon-only rail) with a keyboard-accessible toggle button, `aria-expanded`, `localStorage` persistence, and clean tooltips/labels in collapsed state. |
| **High** | **Broken footer brand image (404).** `footer.blade.php` requests `logo-reverse-102.webp`, `204.webp`, `306.webp`, and `306.png`, none of which exist in `public/img/`. | `resources/views/partials/footer.blade.php` L5–8 | Point header and footer to the new 2026 Brand Kit outlined `.svg` masters (`emplowise-horiz.svg`, `emplowise-reverse.svg`) with WebP fallbacks. |
| **Medium** | **Excessive written copy / cognitive overload.** Pages stack long multi-sentence intros, redundant pillar descriptions, and verbose cards that bury the primary conversion path (`Free HR Audit`). | `pages/home.blade.php`, `pages/what-we-do.blade.php`, `pages/why-emplowise.blade.php`, `config/emplowise.php` | Distill copy to punchy, scannable blocks anchored strictly to the **3 Content Pillars** (*01 Payroll & HR Operations*, *02 Performance & People Insight*, *03 Policy, Compliance & Documentation*) while preserving SEO metadata/routes. |
| **Medium** | **Buried navigation & duplicate footer contact.** Desktop hides 4 core pages inside a `<details>` "Company" dropdown; footer prints the support email twice. | `partials/header.blade.php` L56–71, `partials/footer.blade.php` L11 & L34 | Group sidebar navigation into clear scannable sections (*Core*, *Solutions*, *Resources*) with single-click access and remove duplicate footer email. |

---

## 2. Harsh UI Audit

| Severity | Finding | Evidence in Repo | Fix in Repackage |
| :--- | :--- | :--- | :--- |
| **Critical** | **WCAG contrast failure on primary CTA.** `.btn--teal` uses `--grad-teal` (`#0f766e` → `#0d9488` → `#22d3ee`), dropping white text contrast to ~1.8:1 on the cyan edge. | `public/css/tokens.css` L72, `public/css/components.css` L54 | Replace `.btn--teal` with solid **Forest Emerald (`#065F46`)** (`7.48:1` WCAG AAA contrast with `#FFFFFF`). |
| **High** | **Brand Kit 2026 palette & gradient drift.** `tokens.css` still ships retired cyan/indigo/violet/magenta tokens, multi-stop gradients (`--grad-*`), and aqua glows (`--glow-aqua`) explicitly banned by Brand Kit 2026 Section 04. | `public/css/tokens.css` L19–79, L130–132 | Reconcile `tokens.css` & `theme.css` to the 12 approved 2026 swatches (`#FFFFFF`, `#FAF9F6`, `#F2EFE9`, `#E2DFD7`, `#081B3E`, `#050F26`, `#1C2434`, `#525B6C`, `#065F46`, `#047857`, `#EDF5F1`, `#92400E`) and flat, tactile 1px surfaces. |
| **Medium** | **Legacy raster logos in layout & OG tags.** Header, footer, and `og:image` still reference `logo-primary-*`. | `layouts/app.blade.php` L14, `partials/header.blade.php` L30–37 | Switch to `emplowise-horiz.svg`, `emplowise-reverse.svg`, and `emplowise-horiz-375.webp`. |

---

## 3. Cybersecurity Audit

| Severity | Finding | Evidence in Repo | Fix in Repackage |
| :--- | :--- | :--- | :--- |
| **High** | **CSP defaults to `report_only`.** Browsers log violations instead of blocking unauthorized scripts/frames. | `config/security.php` L20 | Default `SECURITY_CSP_MODE` to `enforce` (configurable via env). |
| **Medium** | **Unvalidated `session_id` in `ChatController`.** Accepts any `string|max:64`, allowing arbitrary session ID injection or collision. | `app/Http/Controllers/Api/ChatController.php` L20 | Enforce strict `uuid` validation rule on `session_id`. |
| **Medium** | **Unbounded CSP report logging.** `CspReportController` logs unvalidated, untruncated browser payloads directly to `single` log channel (log-flooding / log-injection risk). | `app/Http/Controllers/Api/CspReportController.php` L21–31 | Enforce payload size guard, strip control characters, and truncate logged strings to safe lengths. |
| **Medium** | **Weak `vercel.json` CSP header.** Static/Vercel header only sets `frame-ancestors 'none'`. | `vercel.json` L16 | Add hardened static CSP directives (`default-src 'self'`, `object-src 'none'`, `base-uri 'self'`, `frame-ancestors 'none'`, `form-action 'self' https://api.web3forms.com`). |

---

## 4. Code, File Management & Structure Audit

| Finding | Evidence in Repo | Fix in Repackage |
| :--- | :--- | :--- |
| **Orphaned legacy logo files.** `logo-primary-125.webp`, `250.webp`, `375.png`, `375.webp` remain in `public/img/` alongside the new 2026 `.svg` and `.webp` files. | `public/img/` | Remove superseded `logo-primary-*` files so `public/img/` strictly matches Brand Kit 2026 Section 02. |
| **Header/Sidebar markup & CSS coupling.** Navigation logic is split across `header.blade.php`, `layout.css` (1,481 lines), and `app.js`. | `partials/header.blade.php`, `public/css/layout.css` | Cleanly extract collapsible sidebar styles & behavior into `layout.css`, `theme.css`, and `app.js`, and rebuild `public/css/site.css` cleanly. |
| **Duplicated footer & verbose page copy.** | `partials/footer.blade.php`, `pages/home.blade.php`, `pages/what-we-do.blade.php` | Streamline copy to concise pillar-first messaging while keeping all 15 routes, interactive chat, audit wizard, theme toggle, and consent manager 100% functional. |

---

## 5. Strategic Repackage Plan

1. **Design System & Brand Kit 2026 Alignment**: Update `tokens.css` and `theme.css` to the 12 editorial swatches, Forest Emerald (`#065F46`) AAA CTAs, Signal Emerald (`#047857`) accents, and Hairline Sand (`#E2DFD7`) 1px borders.
2. **Collapsible Sidebar Navigation**: Upgrade `partials/header.blade.php`, `layout.css`, and `app.js` with a smooth, persistent collapsible desktop sidebar (`236px` ↔ `72px`) with crisp SVG icons, active-route indicators, dark-mode toggle, and mobile drawer parity.
3. **Pillar-Focused Content Trim**: Tighten `home.blade.php`, `what-we-do.blade.php`, `why-emplowise.blade.php`, and `config/emplowise.php` copy around the 3 core pillars—eliminating fluff while keeping all SEO meta tags, routes, and interactive widgets intact.
4. **Security Hardening**: Enforce CSP by default, validate UUIDs in `ChatController`, sanitize `CspReportController`, and harden `vercel.json`.
5. **Asset Cleanup & Rebuild**: Remove legacy `logo-primary-*` files, wire `emplowise-horiz.svg` / `emplowise-reverse.svg` / `emplowise-horiz-375.webp`, rebuild `public/css/site.css`, and package a clean `.zip` archive ready for deployment.
