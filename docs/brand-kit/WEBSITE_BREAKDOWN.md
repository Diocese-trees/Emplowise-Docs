# Website breakdown, 2026

A structural map of the Emplowise site as it is built: every public route, the
view and controller method behind it, the audience it serves, its SEO role and
its call to action. It also inventories the layout, the interactive modules and
the delivery plumbing. Copy lives in `config/emplowise.php`; this document
describes the mechanism, not new marketing text.

## 1. Sitemap and SEO route matrix

Thirteen rendered routes: twelve public routes indexed in `sitemap.xml` plus the `noindex` pitch deck, and seven legacy `301` redirect routes (`/company-profile` → `/what-we-are`, `/portfolio` → `/what-we-do`, plus five earlier Phase I aliases). Primary sidebar navigation stays uncluttered with four core links (`Home`, `Services`, `Pricing`, `Team`) plus one primary CTA (`Free HR Audit`). Every route renders through `App\Http\Controllers\SiteController` and is pre-rendered by `emplowise:export-static`.

| URI | View | Controller method | Buyer situation | SEO role | Primary CTA |
| --- | --- | --- | --- | --- | --- |
| `/` | `pages/home` | `home` | Founder or SME owner who has outgrown informal HR | Brand head term: remote HR services in Pakistan | Free HR audit |
| `/what-we-are` | `pages/what-we-are` | `whatWeAre` | Buyer checking legitimacy, mission and the 4-jersey squad (`#10/#07/#08/#01`) | Trust and entity page: HR outsourcing company in Pakistan | Meet the team, book audit |
| `/what-we-do` | `pages/what-we-do` | `whatWeDo` | Buyer reviewing 14 plain-language HR services and 4-stage flow | Service catalogue: HR operations outsourcing | Book audit |
| `/why-emplowise` | `pages/why-emplowise` | `whyEmplowise` | Buyer comparing Starter (40k, 3 hires), Business (75k, 5–7 hires), and Custom Slider (40k–120k) | Commercial decision page: why Emplowise, published pricing | Book audit |
| `/what-we-are-building` | `pages/what-we-are-building` | `whatWeAreBuilding` | Buyer evaluating affordable Custom AI ERPs for SMEs | Category page: affordable custom AI ERPs for SMEs | Contact, book audit |
| `/emplostart` | `pages/emplostart` | `emploStart` | Career pivoter or early career candidate, free entry point | Tool page: six modules, career readiness & fair-jobs pledge | Launch EmploStart |
| `/faq` | `pages/faq` | `faq` | Buyer with a specific objection before a call | Long-tail question coverage, FAQPage schema | Book audit |
| `/contact` | `pages/contact` | `contact` | Buyer ready to talk, or a candidate with a question | Contact entity page | Email, free audit |
| `/free-hr-audit` | `pages/audit` | `audit` | Buyer willing to share headcount and pain points | Conversion page: free HR audit in Pakistan | Submit the wizard |
| `/terms` | `pages/legal` | `terms` | Any visitor checking terms before an engagement | Legal terms, low crawl priority | Read the terms |
| `/privacy` | `pages/legal` | `privacy` | Any visitor checking data handling and zero passive tracking | Privacy policy, low crawl priority | Read the policy |
| `/pitch-deck` | `pages/pitch-deck` | `pitchDeck` | Partner or investor reviewing the business model | Presentation surface, `noindex, follow` by default | Play the deck, download PPTX |
| `/docs` | `pages/docs` | `docs` | Buyer or partner gathering brand and company documents | Documentation hub: editable DOCX/PPTX & technical notes | Download a document, book audit |

The SEO audit (`emplowise:seo-audit`) asserts uniqueness across titles, descriptions, primary and secondary keywords for all 13 routes.

### Legacy URLs

A static host cannot issue a 301, so each legacy URL becomes a tiny redirect
document written by the exporter. All seven keep a `noindex, follow` robots meta
and a canonical pointing at the destination.

| Legacy URI | Destination | Laravel | Static export |
| --- | --- | --- | --- |
| `/pricing` | `/why-emplowise` | 301 | `pricing/index.html` meta refresh |
| `/career-hub` | `/emplostart` | 301 | `career-hub/index.html` meta refresh |
| `/student-hub` | `/emplostart` | 301 | `student-hub/index.html` meta refresh |
| `/ai-automation` | `/what-we-are-building` | 301 | `ai-automation/index.html` meta refresh |
| `/team` | `/what-we-are#team` | 301 | `team/index.html` meta refresh |
| `/company-profile` | `/what-we-are` | 301 | `company-profile/index.html` meta refresh |
| `/portfolio` | `/what-we-do` | 301 | `portfolio/index.html` meta refresh |

### 404

`resources/views/errors/404.blade.php` renders the dynamic 404; the exporter
writes a matching root `404.html` with the same CSP meta and the pre-paint theme
bootstrap, so GitHub Pages serves a branded page for any unknown path.

## 2. Layout and partial inventory

| File | Role |
| --- | --- |
| `resources/views/layouts/app.blade.php` | Document head (title, description, canonical, OG/Twitter, JSON-LD `Organization` + `ProfessionalService` + offer catalog), theme bootstrap, `site.css`, body shell, `@stack('styles')` and `@stack('scripts')` for page-level assets |
| `resources/views/partials/header.blade.php` | Brand lockup, primary navigation, theme toggle, audit CTA |
| `resources/views/partials/footer.blade.php` | Footer brand column, company links, resource links, legal links, consent opener |
| `resources/views/partials/chat.blade.php` | Assistant launcher and panel; ships the knowledge base to the browser |
| `resources/views/partials/consent.blade.php` | Consent banner and preferences dialog |
| `resources/views/partials/social-links.blade.php` | Shared social row, filtered by context |
| `resources/views/partials/team-showcase.blade.php` | Tabbed team profiles on `/what-we-are` |
| `resources/views/partials/emplostart/{ats,interview,profile}.blade.php` | The three server-backed tool panels inside `/emplostart` |
| `resources/views/components/icon.blade.php` | Inline SVG icon component |
| `resources/views/pages/*.blade.php` | One file per route, all data injected from config |

Each page sets `@section('title')`, `@section('meta_description')` and, where it
differs, `@section('og_image')`. The layout computes the canonical from
`url()->current()` and keeps it absolute; `ForcePublicUrl` later collapses
same-origin absolute URLs to root-relative ones while preserving canonicals, OG
images and JSON-LD.

## 3. Interactive modules

### 3.1 Free HR Audit wizard (`/free-hr-audit`)

Four steps: contact, company and headcount, pain points, scheduling. The form is
`novalidate` by design and validates in JavaScript so the error text sits next to
the field; the server repeats every rule in `AuditRequestController`.

- Server rules: name 2 to 120 characters, company 2 to 160, RFC email, phone
  `[0-9+\-\s()]{7,40}`, headcount band in five values, 1 to 6 pain points from a
  fixed list, notes up to 1500, date from today to 60 days ahead, one of three
  slots, consent accepted.
- Honeypot: a hidden `website` field. A filled value returns `202` and stores
  nothing.
- Success returns `201` with `message`, `reference` (`EMP-YYMMDD-XXXX`),
  `preferred_date`, `preferred_slot` and `next_step`.
- Progress is announced through `#wizard-label` (`aria-live="polite"`,
  `aria-atomic="true"`); the form carries `aria-busy` while submitting.
- Drafts: `sessionStorage` key `emplowise_audit_draft` for the in-progress
  wizard.
- Static build: the exporter rewrites the endpoint to Web3Forms and injects the
  hidden `access_key` when one is configured. With no key the form is marked
  `data-audit-nokey="1"`, never posts, and offers a `mailto:` fallback.

### 3.2 EmploStart launcher (`/emplostart`)

EmploStart is a standalone, permanently free career app with six modules:
career pivot planner, career reimagination lab, market assessment, ATS resume
analyser, interview prep, and profile builder. `/emplostart` is a launcher: a
hero, a six-module map, a "what runs where" disclosure, the Fair Jobs and Fair
Wages pledge, and a prominent link to the app at `emplowise.emplostart_url`
(override with `EMPLOSTART_URL`).

| Layer | Detail |
| --- | --- |
| Launcher copy | `config/emplowise.php` → `copy.emplostart`, `emplostart_modules`, `fair_jobs_pledge` |
| App URL | `config/emplowise.php` → `emplostart_url` |
| Runtime on this site | none: no tool panels, no engine scripts, no `/api/student/*` routes |
| Privacy | the app runs locally by default; AI is opt-in and consent-gated |
| Pledge | voluntary SDG 4, 8 and 10 alignment with no UN endorsement claim |

The product repo (`EmploStart`) owns the six engines, its engine tests, and its
static Pages workflow. The main site only links out, so the marketing build stays
small and both products can ship independently.

### 3.3 Assistant (`public/js/chat.js`) & Groq Translation Layer

Compact `38px` pill launcher backed by deterministic intent scoring, bilingual English/Urdu/Roman Urdu input normalization (`translateInput`), and local rules aligned verbatim with `App\Services\EmplowiseAssistant`. When `GROQ_API_KEY` is configured on the PHP host, the server calls Groq Free Tier (`llama-3.3-70b-versatile` primary, `llama-3.1-8b-instant` fallback via `App\Services\GroqClient`) and falls back to `AlibabaCloudClient` or deterministic rules (`source: fallback`) when offline or on static GitHub Pages / Vercel hosts.

## 4. Assets, bundles and subpath hosting

- `App\Support\CssBundles` concatenates and minifies `public/css/*.css` into one
  checked-in `site.css` bundle loaded everywhere. Edit sources, then run
  `php artisan emplowise:bundle-css`.
- The showcase pages add `public/css/showcase.css` through `@push('styles')`,
  so `/`, the launcher and the other Phase I pages load zero bytes of it. The deck
  adds `public/js/deck.js` through `@push('scripts')`.
- `asset_v()` appends `?v=<filemtime>` to CSS, JS and image URLs. Because the
  value is the file's own mtime, a regenerated bundle busts the cache without a
  deploy step.
- `App\Http\Middleware\ForcePublicUrl` keeps generated URLs usable behind a
  proxy and collapses same-origin absolute URLs to root-relative ones, with a
  keep-list for canonicals, OG images, Twitter images and JSON-LD.
- `emplowise:export-static` rewrites `href`/`src`/`srcset` prefixes to the
  project base (`/Emplowise-Website-Phase-I/`), appends a trailing slash to
  directory links, quotes the canonical and `og:url` at the served URL, and
  copies `css/`, `js/`, `img/`, `fonts/` and now `downloads/`.
- Download links in the showcase views are built with `asset_v()` so the same
  markup works at `/downloads/...` in Laravel and at
  `https://<user>.github.io/<repo>/downloads/...` on the static build.

## 5. Security posture

| Control | Laravel | Static export |
| --- | --- | --- |
| CSP | `SecurityHeaders` header, `SECURITY_CSP_MODE=report_only` or `enforce` | `<meta http-equiv="Content-Security-Policy">` injected by the exporter |
| `script-src` | `'self'` plus the SHA-256 hash of the single inline theme bootstrap | Same hash, same bytes |
| Inline styles | Forbidden; utilities live in `inline.css` | Forbidden; asserted by `ExportStaticTest` |
| HSTS | Only on HTTPS requests, `includeSubDomains` and `preload` | GitHub's own header; documented limitation |
| Frame denial | `X-Frame-Options: DENY` plus `frame-ancestors 'none'` | `frame-ancestors` cannot be delivered by a meta CSP |
| Other headers | nosniff, referrer policy, permissions policy, COOP, CORP | Provided by GitHub Pages defaults |
| Reporting | `POST /api/csp-report` (throttled 120/min) plus `report-uri` | No collector; the meta policy is report-free |

`SecurityHeadersTest` asserts the header contract. `ExportStaticTest` asserts
that no exported page keeps an inline script other than the hashed bootstrap,
that the CSP meta carries the hash, and that no page still calls `/api/*`.

## 6. What this document deliberately omits

Pricing, service names, team biographies and FAQ answers are in
`config/emplowise.php` and repeated verbatim in
[`COMPANY_PROFILE.md`](COMPANY_PROFILE.md). Keeping one copy avoids the drift
that fills stale brochures with last quarter's prices. Unresolved commercial
details stay in the Open Evidence Ledger in [`README.md`](README.md).
