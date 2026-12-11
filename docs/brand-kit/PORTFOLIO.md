# Emplowise portfolio, 2026

Proof of work that exists in the repository, described in the same language a
buyer would use. This is not a client list. Emplowise has no published client
case studies yet, and this document does not invent any.

## Evidence policy

Four rules govern every entry below.

1. **Repo proof or nothing.** A shipped artifact is listed only if the code,
   command or document that produces it is in the working tree. Each entry names
   the file or command that proves it.
2. **Behaviour over assertion.** Where a number appears, it is the count of items
   in the repository (routes, tests, fixtures), not a business result.
3. **No borrowed proof.** No client logo, testimonial, revenue figure, award or
   market size is used. Tier 5 and tier 6 material from
   [`BRANDING_GUIDELINES.md`](BRANDING_GUIDELINES.md) never appears as evidence.
4. **Honest status.** Something pre-launch is labelled pre-launch. Something
   planned is labelled planned. The AI automation division is explicitly
   pre-launch on the public site, and it is not presented here as shipped.

## Section A: Verified shipped artifacts

### A1. Phase I web platform

**Problem.** A remote HR service with published prices needs a credible public
surface that works on a free host, without a server bill and without inventing
proof.

**Strategy.** Build the site twice from one codebase: a Laravel application for
the hosted environment, and a static export for GitHub Pages. Keep every public
sentence in one config file so the two builds cannot drift.

**Capabilities.**

- 12 indexed sitemap routes plus the `noindex` pitch deck (13 rendered routes) and 7 legacy `301` redirects managed by `SiteController` and `config/emplowise.php`.
- Collapsible `236px ↔ 72px` desktop sidebar (`Home`, `Services`, `Pricing`, `Team` + `Free HR Audit` CTA) with 11 outlined `.svg` vector logos, `Outfit` + `Plus Jakarta Sans`, and Vite + GSAP 3 self-hosted motion (`public/build/motion.js`).
- A strict CSP (`enforce` mode by default) with a single hashed inline script, self-hosted fonts, and zero passive visitor tracking.
- A four-step Free HR Audit wizard + interactive `PKR 40,000–120,000` Custom Retainer pricing slider (`public/js/pricing.js`), plus Web3Forms / mailto static fallback.
- A compact `38px` `Ask Emplowise` assistant powered by Groq Free Tier (`GROQ_API_KEY`) with English, Urdu, and Roman Urdu translation and full local deterministic parity (`public/js/chat.js`).
- EmploStart standalone six-module app linked from `/emplostart` plus Custom AI ERPs positioning on `/what-we-are-building`.

**Repo proof.** `routes/web.php`, `resources/views/`, `public/css/`, `public/js/`, `tests/Feature/` (**57 tests, 892 assertions**), `.github/workflows/ci.yml`, `.github/workflows/publish-static.yml`, `docs/STATIC_HOSTING.md`.

### A2. EmploStart: standalone, local-first career app

**Problem.** Career tools that need a live API fail on a static host, and
embedding heavy tool UI in a marketing site slows both products down.

**Strategy.** Split EmploStart into its own static app repo with six local engine
modules, a Non-AI default, and consent-gated AI, then link to it from a fast
launcher page on the main site.

**Capabilities.**

- Six modules: career pivot planning, career reimagination, market assessment,
  ATS resume analysis, interview prep, and profile building.
- Deterministic local engines that make no network call, plus optional AI only
  after explicit consent.
- Engine tests in the product repo, a static Pages workflow, and a launcher that
  discloses what runs where.
- No account, no payment, and no advertising inside the tools.

**Repo proof.** `EmploStart/js/engines/`, `EmploStart/tests/engines.test.mjs`,
`EmploStart/.github/workflows/pages.yml`,
`resources/views/pages/emplostart.blade.php`, `config/emplowise.php`.

### A3. Free HR Audit diagnostic

**Problem.** A free audit that is really a sales form wastes the buyer's time and
produces nothing usable.

**Strategy.** Ask only what the first useful conversation needs: who you are,
how many people you have, which people problems are live, when you are
available. Then hand it to a named lead with a gap map.

**Capabilities.**

- Four steps, about four minutes, inline validation tied to the offending step,
  `aria-live` progress and `aria-busy` during submit.
- Honeypot, throttling at 15 per minute, server-side validation mirroring the
  client rules.
- Reference number `EMP-YYMMDD-XXXX`, preferred date and slot echoed back, a
  written next step.
- Static build: Web3Forms when a key is configured, an inert form with an email
  fallback when it is not.

**Repo proof.** `app/Http/Controllers/AuditRequestController.php`,
`resources/views/pages/audit.blade.php`, `public/js/audit.js`,
`tests/Feature/SiteAndApiTest.php`, `app/Console/Commands/ExportStatic.php`.

### A4. 2026 brand system

**Problem.** The site had grown a visual language faster than it had a written
one: gradients, extra accents and glow shadows that no document governed.

**Strategy.** Write the system down, reconcile it against the live CSS, and name
each drift instead of pretending the CSS already matched.

**Capabilities.**

- Twelve-swatch editorial palette (`#081B3E`, `#065F46`, `#047857`, `#FAF9F6`, `#F2EFE9`, `#E2DFD7`, `#EDF5F1`), vector SVG lockups, and `Outfit` + `Plus Jakarta Sans` self-hosted fonts.
- Computed WCAG pairings (`7.48:1` AAA white-on-emerald primary buttons, `>= 14:1` body text contrast).
- Eliminated legacy gradients, cyan wash drift, and glow tokens in `public/css/tokens.css` (`DESIGN.md`).
- Seven Markdown sources and editable Office deliverables (`6` DOCX + `1` PPTX + Letters Library) verified cleanly by `verify-office.py`.

**Repo proof.** `docs/brand-kit/`, `public/css/tokens.css`,
`public/css/theme.css`, `tools/brand-kit/`, `public/downloads/`.

## Section B: Repo-verified supporting systems

These are engineering artifacts, not client work. They are listed because they
are real, inspectable and relevant to how the platform is maintained.

| System | What it does | Proof |
| --- | --- | --- |
| Static export pipeline | Renders 13 routes, seven redirect stubs, 404, sitemap (`12` indexed URLs), robots and CSP meta | `app/Console/Commands/ExportStatic.php`, `tests/Feature/ExportStaticTest.php` |
| CSS & Vite motion bundles | Concatenates CSS into `site.css` + builds self-hosted GSAP 3 `public/build/motion.js` | `App\Support\CssBundles`, `vite.config.js`, `resources/js/motion.js` |
| SEO copy audit | Enforces 13 routes: title/description lengths, unique keywords, banned words, em dashes and pricing facts | `app/Console/Commands/EmplowiseSeoAudit.php` |
| CI gate | Bundle freshness, JS syntax, SEO audit, **57 tests (892 assertions)**, Vercel config parity | `.github/workflows/ci.yml` |
| Dual & Vercel deployment | GitHub Pages (`gh-pages`), Vercel static configuration (`vercel.json`) and private WIP mirror | `docs/REPO_TOPOLOGY.md`, `docs/VERCEL.md` |
| Security headers | Enforced CSP with hashed inline bootstrap, UUID validation in `ChatController`, sanitized CSP logging | `app/Http/Middleware/SecurityHeaders.php`, `tests/Feature/SecurityHeadersTest.php` |
| Groq translation assistant | Free-tier Groq API client + English/Urdu/Roman Urdu translation with deterministic offline parity | `app/Services/EmplowiseAssistant.php`, `app/Services/GroqClient.php` |
| Office generator | Python builders generating 6 DOCX + 1 PPTX on Brand Kit 2026 tokens verified by OOXML check | `tools/brand-kit/build-docx.py`, `build-pptx.py`, `verify-office.py` |

## Section C: Client case study proof standard

No client case study appears in this portfolio because none has been cleared for
publication. A case study will be added only when all five conditions below are
met. This is the standard, written down so a future case study cannot be
assembled from memory.

1. **Written permission.** The client has agreed in writing to be named, and to
   the specific numbers and quotes used.
2. **Baseline.** The starting state is measured and dated before the engagement:
   headcount, payroll cycle time, open people issues, documentation coverage, or
   whichever metric the case study claims to move.
3. **Method.** The four stages are described concretely enough that a reader can
   see what was installed, not just that "HR was transformed".
4. **Outcome with a source.** Any percentage or saving traces to a client record,
   not an estimate. If the client will not share the number, the case study uses
   a qualitative outcome in the client's own words.
5. **Limits.** The case study states what did not change, how long the result
   held, and what the engagement did not cover.

Until then, the honest proof is the shipped platform: the code, the tests, the
documents and the published prices. Anything else would be fiction with a logo
attached.

## Section D: Internal verification notes

Stripped from the DOCX and never rendered on the site.

- [To Verify: Whether any past or current client has agreed to a named case
  study, and under what terms.]
- [To Verify: Baseline metrics the business already records (audits per month,
  retention, payroll cycle time) that could become tier 1 evidence.]
- [To Verify: Permission to publish any employee-engagement figures from past HR
  work as a company-level credential rather than a personal one.]
- [To Verify: Whether the mirror repository can be cited publicly or must stay
  private.]
- [To Verify: Any partner or accelerator relationship that could be named
  alongside the platform.]
- [To Verify: A launch date for the AI automation division; today the public site
  says pre-launch, and this portfolio must not imply otherwise.]
