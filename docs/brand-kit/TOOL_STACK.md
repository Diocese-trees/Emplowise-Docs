# Tool stack, 2026

Verified from the working tree on 2026-11-23. Every version below is either
pinned in a manifest or observed from the installed tool; nothing is aspirational.
The upgrade ledger at the end lists work that is *not* in this build so it cannot
be mistaken for a shipped capability.

## 1. Backend

| Piece | Version | Evidence |
| --- | --- | --- |
| PHP | 8.3.x, tested on 8.3.33 | `composer.json` requires `^8.3`; runtime reports 8.3.33 |
| Laravel | 13.43.0 | `php artisan --version`; `composer.json` requires `^13.17` |
| laravel/tinker | ^3.0 | `composer.json` |
| Database | SQLite by default, any Laravel driver supported | `.env.example` sets `DB_CONNECTION=sqlite` |
| Sessions and cache | Database driver by default; array driver in tests and in the static export | `.env.example`, `phpunit.xml`, `ExportStatic` |
| Required PHP extensions | `mbstring`, `openssl`, `curl`, `json`, `pdo_sqlite` (plus `dom`, `fileinfo`, `tokenizer`, `xml`, `ctype` in CI) | `.github/workflows/ci.yml` |

Application layers:

- `app/Http/Controllers/SiteController.php` renders every page with config data.
- `app/Http/Controllers/AuditRequestController.php` validates and persists the
  audit intake.
- `app/Http/Controllers/Api/{ChatController,CspReportController}.php` serve the
  assistant and CSP reports.
- `app/Services/{EmplowiseAssistant,GroqClient,AlibabaCloudClient}.php` hold intent scoring, English/Urdu/Roman Urdu translation normalization, Groq Free Tier completion calls, and Model Studio fallback. The EmploStart engines live in the standalone product repo.
- `app/Support/{CssBundles,ThemeBootstrap,helpers}.php` own the CSS bundles, the
  hashed inline theme script and `asset_v()`.
- `app/Http/Middleware/{SecurityHeaders,ForcePublicUrl}.php` emit the security
  policy and keep URLs valid behind a proxy.

## 2. Front end

| Piece | Choice | Evidence |
| --- | --- | --- |
| Templating | Blade | `resources/views` |
| CSS | Plain CSS with custom properties, no framework, no preprocessor | `public/css/tokens.css` |
| Bundling | `php artisan emplowise:bundle-css` (CSS) + `vite build` (`resources/js/motion.js` → `public/build/motion.js`) | `App\Support\CssBundles`, `vite.config.js` |
| JavaScript | Vanilla ES2017+ (`public/js/*`) + self-hosted GSAP 3 (`gsap` + `ScrollTrigger`) for motion, splash, page loader, and prefetching | `public/js`, `resources/js/motion.js` |
| Fonts | Self-hosted Outfit 600/700 and Plus Jakarta Sans 400/500/600, latin subset only | `public/css/fonts.css`, `public/fonts` |
| Icons | Inline SVG component | `resources/views/components/icon.blade.php` |
| Images | Committed PNG/WebP derivatives, `<picture>` with `srcset` | `public/img` |

The site compiles its GSAP motion bundle via Vite (`npm run build` → `public/build/motion.js`) while keeping CSS and core interactive scripts self-hosted in `public/` with zero external CDN origins, preserving strict CSP `'self'` and Vercel/static export compatibility.

Client scripts, all loaded with `defer`:

| File | Loaded on | Role |
| --- | --- | --- |
| `theme.js` | every page | theme toggle and persistence |
| `app.js` | every page | shell behaviour, header, to top, scroll progress |
| `consent.js` | every page | consent banner and preferences |
| `chat.js` | every page | assistant panel and local knowledge base |
| `home.js` | `/` | home-only enhancements |
| `faq.js` | `/faq` | accordion |
| `audit.js` | `/free-hr-audit` | four-step wizard, drafts, inline validation |
| `pricing.js` | `/why-emplowise` | interactive PKR 40,000–120,000 Custom Retainer slider |
| `deck.js` | `/pitch-deck` only | slide navigation and counter |
| `build/motion.js` | every page | Vite-bundled GSAP 3 + ScrollTrigger animations, loader and prefetching |

## 3. AI, forms and parity

| Piece | Detail |
| --- | --- |
| Primary AI provider | Groq Free Tier (`console.groq.com`), OpenAI-compatible `/chat/completions` (`llama-3.3-70b-versatile`, fallback `llama-3.1-8b-instant`) |
| Secondary fallback | `AlibabaCloudClient` (`qwen-max`, `kimi`), then deterministic local rules (`source: fallback`) |
| Translation layer | English, Urdu (`\p{Arabic}`), and Roman Urdu HR term normalization inside `EmplowiseAssistant` & `chat.js` |
| Booking form, Laravel | `POST /api/audit`, throttled 15/min, SQLite `audit_requests` |
| Booking form, static | Web3Forms with a repository secret; keyless builds are inert |
| Chat routing harness | `tools/parity/check-chat-routing.mjs`, needs a served export and headless Chromium |

## 4. Delivery

| Target | Mechanism |
| --- | --- |
| GitHub Pages | `publish-static.yml` exports and force-pushes `build/static` to `gh-pages`; Pages serves that branch |
| Docker | Multi-stage `Dockerfile` (composer builder, then `php:8.3-apache`), `docker-compose.yml` with SQLite, storage and DB volumes, `deploy/entrypoint.sh` migrates and caches at start-up |
| Nginx | `deploy/nginx.conf.example`, `deploy/apache-php.ini` for PHP-FPM tuning |
| Apache | `a2enmod rewrite headers expires`, document root forced to `public/` |
| Static export | `php artisan emplowise:export-static <path> --base= --audit-key=` |

GitHub Pages cannot send custom headers. Everything the PHP middleware emits is
therefore a *Laravel* guarantee; on the static build only the `<meta>` CSP
travels with the page. The limitation is documented in `README.md` and in
[`WEBSITE_BREAKDOWN.md`](WEBSITE_BREAKDOWN.md).

## 5. Tests and quality gates

| Gate | Command | Count |
| --- | --- | --- |
| Feature suite | `php artisan test` | **57 tests, 892 assertions**, covering routes, 301 redirects, export assets, Vercel config parity, and Office download checks |
| SEO copy audit | `php artisan emplowise:seo-audit` | 13 public routes: title 45 to 60 characters, description 135 to 155, unique keywords, primary keyword in title, h1, intro and h2 |
| Security headers | `php artisan test --filter=SecurityHeadersTest` | enforced CSP, HSTS over HTTPS, nosniff, frame denial, permissions policy |
| Static export | `php artisan test --filter=ExportStaticTest` | 13 rendered routes + 7 redirect stubs, subpath assets, CSP meta, no inline script or style |
| Chat routing | `node tools/parity/check-chat-routing.mjs` | served export plus headless Chromium |
| JS syntax | `node --check` on every script | all files in `public/js` |
| Bundle freshness | `emplowise:bundle-css` then `git diff --exit-code` | `site.css` |
| Office files | `python Emplowise-Docs/generators/verify_office.py` | 6 DOCX + 1 PPTX, size, OOXML, logo, no raw Markdown or verification notes |

`composer.json` also ships `laravel/pint` for style, `phpunit/phpunit` 12.5,
`mockery/mockery`, `nunomaduro/collision` and `fakerphp/faker` as dev
dependencies. None of them run at request time.

## 6. Brand-kit tooling

| Piece | Detail |
| --- | --- |
| Runtime | Python 3.11 or newer, isolated in `Emplowise-Docs/generators/.venv` |
| Libraries | `python-docx`, `python-pptx`, `Pillow` (pinned in `Emplowise-Docs/generators/requirements.txt`) |
| Builders | `Emplowise-Docs/generators/build_docx.py`, `build_pptx.py` |
| Verifier | `Emplowise-Docs/generators/verify_office.py` |
| Output | Built in `Emplowise-Docs/exports/`, then synced to `public/downloads/*.docx` and `*.pptx` |
| Why Python | the site has no Node build step; keeping the generator in Python prevents a second JavaScript toolchain and keeps `package.json` out of the repository root |

## 7. Upgrade ledger for Phase II

These are known gaps, not hidden debt. Each one names the trigger that would
justify the work.

| Item | Current state | Trigger to upgrade |
| --- | --- | --- |
| Logos | 11 outlined `.svg` vector masters + `.webp`/`.png` fallbacks shipped | Keep vector masters in sync with `DESIGN.md` |
| Asset pipeline | Hand-rolled PHP minifier, no cache-busting manifest beyond `filemtime` | A second product surface or a designer who needs Sass |
| Database | SQLite file, migrations only for `audit_requests` and `chat_messages` | Multiple writers, reporting queries, or a hosted MySQL/Postgres instance |
| Admin UI | None; submissions are read from the database | More than a handful of audits a week |
| Authentication | None on the public site | Any client-facing portal or per-client reporting |
| Assistant evaluation | Fixture parity and routing tests only | A model upgrade that changes tone or intent boundaries |
| Market sizing | Qualitative wedge only | A fundraising process that requires a sourced TAM/SAM/SOM |
| Office branding | Paragraph and table styling in generated DOCX/PPTX, no `.dotx`/`.potx` template files | Brand team wants locked templates with protected styles |

## 8. Deliberately absent

No TypeScript, no bundler, no CSS framework, no component library, no
authentication scaffold, no queue worker in the request path, and no analytics
that fire before consent. The repository's own rule is that a tool earns its
place in the request path or in CI; everything else is optional tooling.
