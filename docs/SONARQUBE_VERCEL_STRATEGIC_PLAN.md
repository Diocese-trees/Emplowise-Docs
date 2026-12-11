# Emplowise Strategic Plan: Code Quality (SonarQube), Repo Debloat & Vercel Deployment

> **Date:** 2026-12-11  
> **Repository:** `Diocese-trees/Emplowise-Website-Phase-I`  
> **Scope:** Plain-English language breakdown, SonarQube-aligned code quality & security plan, repository debloating, and production deployment on **Vercel** with a custom domain.

---

## 1. Plain-English Guide: What Every Language in This Repo Does

If you are not a full-time developer, here is what each language and file type in this repository actually does:

| Language / Format | Where It Lives | What It Does in Plain English |
| :--- | :--- | :--- |
| **PHP** | `app/`, `routes/`, `config/`, `database/` | The **backend brain**. Decides which page to show for each URL (`/`, `/what-we-do`, `/free-hr-audit`), validates form submissions, runs the AI assistant fallback rules, and exports the entire site into plain HTML files for GitHub Pages and Vercel. |
| **Blade (`.blade.php`)** | `resources/views/` | **HTML templates with PHP placeholders**. Instead of copying the header, sidebar, and footer into 15 separate HTML files, Blade lets us write the layout once (`layouts/app.blade.php`) and inject each page's content cleanly. |
| **CSS** | `public/css/` | **Visual styling** (colors, fonts, spacing, dark mode, collapsible sidebar, mobile layout). Source files are edited in `public/css/*.css` and combined into one minified `public/css/site.css` file so browsers load everything in a single fast request. |
| **JavaScript (JS)** | `public/js/`, `resources/js/` | **Browser interactivity**. Handles the dark/light theme toggle, collapsible sidebar memory, mobile menu drawer, 4-step HR audit form validation, chat widget, and GSAP animations (`resources/js/motion.js` → `public/build/motion.js`). |
| **Shell (`.sh` / `.yml`)** | `deploy/`, `.github/workflows/` | **Automation scripts**. Shell commands tell Docker servers how to boot PHP (`deploy/entrypoint.sh`) and tell GitHub Actions how to run tests and publish the site to GitHub Pages or Vercel automatically when you push code. |
| **Python** | `tools/` | **Helper scripts**. Generates Word/PowerPoint Brand Kit files (`tools/brand-kit/`) and runs automated browser UX checks (`tools/ux-gate/check.py`). Not needed to run the website itself. |
| **JSON** | `composer.json`, `package.json`, `vercel.json` | **Configuration lists**. `composer.json` lists PHP packages, `package.json` lists JS build tools (`vite`, `gsap`), and `vercel.json` tells Vercel how to route URLs, cache files, and enforce security headers. |

---

## 2. SonarQube Code Quality, Security & Maintainability Plan

> **Note:** `sonarqube-cli` and the SonarQube MCP server are not yet connected on this local machine. A ready-to-use [`sonar-project.properties`](../sonar-project.properties) file has been added at the repository root so you can connect SonarQube Cloud or SonarQube Server immediately.

### A. Static Inspection Findings (SonarQube Categories)

| Category | Finding | Current Status | Recommended Next Change |
| :--- | :--- | :--- | :--- |
| **Security Hotspots** | Default CSP was `report_only`; `ChatController` accepted non-UUID `session_id`; `CspReportController` logged unbounded payloads; `vercel.json` only set `frame-ancestors`. | **Fixed** on `main` (`63402fb`) | Keep `SECURITY_CSP_MODE=enforce` and add SonarQube PR decoration in `.github/workflows/ci.yml`. |
| **Bloat & Dead Assets** | `docs/media/*.jpg` held 10 stale pre-2026 screenshots (~966 KB), plus 5 superseded planning docs (`EMPLOSTART_CHAT_*`, `UX-*`) and orphaned `logo-primary-*` images. | **Cleaned** in this update | Keeps git clone size lean and prevents SonarQube from scanning outdated artifacts. |
| **Maintainability (Code Smell)** | `config/emplowise.php` is 96.5 KB (1,605 lines) in a single array, making edits harder for non-developers. | Documented | Phase II: Split `config/emplowise.php` into focused config files (`config/emplowise_seo.php`, `config/emplowise_faqs.php`) while merging them in `AppServiceProvider`. |
| **CSS Duplication** | 11 separate stylesheets in `public/css/` (`pages.css` alone is 72 KB) with some legacy rules from pre-2026 layouts. | Documented | Phase II: Audit unused selectors in `pages.css` and `layout.css` using PurgeCSS/LightningCSS inside Vite. |
| **Generated Bundle Exclusions** | Without `sonar.exclusions`, SonarQube flags minified `public/css/site.css` and `public/build/motion.js` as thousands of false-positive style issues. | **Fixed** | Added `sonar-project.properties` excluding `vendor/`, `node_modules/`, `public/css/site.css`, `public/build/`, and `public/downloads/`. |

### B. How to Connect SonarQube Cloud (3 Steps)
1. Sign in to [SonarQube Cloud](https://sonarcloud.io) with your GitHub account and import `Diocese-trees/Emplowise-Website-Phase-I`.
2. Add `SONAR_TOKEN` to GitHub **Settings → Secrets and variables → Actions**.
3. Add the official `SonarSource/sonarqube-scan-action` step to `.github/workflows/ci.yml` — it will automatically read `sonar-project.properties`.

---

## 3. Repository Debloating Summary

Removed ~1.1 MB of stale, unreferenced files from the repository:
- **Removed `docs/media/*.jpg`** (10 old pre-redesign screenshots, ~966 KB) that no longer matched the 2026 Brand Kit UI.
- **Removed superseded planning docs**: `docs/EMPLOSTART_CHAT_RESEARCH.md`, `docs/EMPLOSTART_CHAT_STRATEGY.md`, `docs/EMPLOSTART_CHAT_UPGRADE_PLAN.md`, `docs/UX-HYPOTHESES.md`, and `docs/UX-METRICS.md`.
- **Previously removed**: `public/fonts/montserrat-e56e84e5-latin.woff2` and orphaned `public/img/logo-primary-*` rasters.

---

## 4. Vercel Deployment Plan (`vercel-plugin`)

Emplowise is already pre-configured for **Vercel** via [`vercel.json`](../vercel.json) and [`.github/workflows/deploy-vercel.yml`](../.github/workflows/deploy-vercel.yml). Because Vercel serves static/Edge assets fastest and does not run PHP-FPM natively without a custom runtime, the cleanest production architecture is **Static Export on GitHub Actions → Vercel**.

### Step-by-Step Deployment Checklist
1. **Create / Link the Vercel Project**:
   - In the Vercel Dashboard (or `vercel link` via CLI), create a project for `Emplowise-Website-Phase-I` with Framework Preset **Other** (no remote build command needed when using `.github/workflows/deploy-vercel.yml`).
2. **Set GitHub Repository Secrets & Variables**:
   - **Secrets** (`Settings → Secrets and variables → Actions`):
     - `VERCEL_TOKEN` (from Vercel Account Settings → Tokens)
     - `VERCEL_ORG_ID` & `VERCEL_PROJECT_ID` (from `.vercel/project.json` after `vercel link`)
     - `WEB3FORMS_ACCESS_KEY` (so the `/free-hr-audit` wizard submits live emails)
   - **Variables**:
     - `VERCEL_ENABLED` = `true`
     - `STATIC_BASE_URL` = `https://yourdomain.com` (your custom domain)
3. **Attach Your Custom Domain in Vercel**:
   - Go to **Vercel Project → Settings → Domains → Add Domain** (e.g. `emplowise.com` and `www.emplowise.com`).
   - Point your domain registrar's DNS to Vercel (`A` record `76.76.21.21` for apex, `CNAME` `cname.vercel-dns.com` for `www`). Vercel provisions automatic HTTPS/SSL.
4. **Verify Production Headers & Caching**:
   - `vercel.json` automatically enforces:
     - `cleanUrls: true` and `trailingSlash: true`
     - 1-year `immutable` caching on `/build/(.*)` (`motion.js`)
     - Hardened `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options: DENY`, and `X-Content-Type-Options: nosniff`.
