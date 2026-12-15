# Tool Stack, 2026

> **Architecture across Emplowise and EmploStart** · *Source: `docs/brand-kit/TOOL_STACK.md`*
>
> Verified inventory of runtime frameworks, static export plumbing, browser-local parsers, optional `$0` AI routing, and automated QA gates across `Emplowise-Website-Phase-I`, `EmploStart`, and `Emplowise-Docs`.

## 1. Emplowise Web Platform (`Emplowise-Website-Phase-I`)

| Layer | Technology & Role | Verification / Evidence |
| --- | --- | --- |
| Backend & Static Compiler | PHP `8.3` + Laravel `13`, pre-rendered via `php artisan emplowise:export-static` | `app/Console/Commands/ExportStatic.php`, `.github/workflows/publish-vercel-branch.yml` |
| Production Hosting | Vercel static production (`https://emplowise.vercel.app/` from `vercel-static` branch) + GitHub Pages (`gh-pages`) + private mirror sync | `vercel.json`, `.github/workflows/publish-static.yml` |
| Styling & Bundle | Vanilla CSS custom properties bundled deterministically into `public/css/site.css` (`249 KB`) | `public/css/tokens.css`, `theme.css`, `chat.css`, `pages.css`, `bundle_css.py` |
| Typography | Self-hosted `Outfit` (`600/700`) + `Plus Jakarta Sans` (`400/500/600`) `.woff2` subsets | `public/css/fonts.css`, `public/fonts/` |
| Interactive Modules | Zero-`innerHTML` vanilla ES modules (`chat.js`, `pricing.js`, `faq.js`, `audit.js`, `home.js`, `app.js`, `theme.js`) | Verified by `audit_emplowise_code.mjs` (`INNERHTML_FILES: []`) |
| Chatbot Engine | Roman `Emplobot`: deterministic 72-node Sorensen-Dice pillar engine + optional browser-only `sessionStorage` Groq API toggle (`COUNSEL` / `SETTINGS` tabs) | `resources/views/partials/chat.blade.php`, `public/js/chat.js`, `public/css/chat.css` |
| Security Policy | Enforced CSP (`script-src 'self'` hash + `style-src 'self'`, `connect-src 'self' https://api.web3forms.com https://api.groq.com`), HSTS, `X-Frame-Options: DENY` | `vercel.json`, `Tests\Feature\SecurityHeadersTest` |

## 2. EmploStart Local-First App (`EmploStart`)

| Layer | Technology & Role | Verification / Evidence |
| --- | --- | --- |
| Runtime Model | Zero-backend PWA (`https://emplostart.vercel.app/`), installable locally, offline Service Worker (`sw.js`) | `manifest.webmanifest`, `sw.js`, `phase5-pwa-contract.test.mjs` |
| Encrypted Storage | WebCrypto `AES-GCM-256` IndexedDB vault + session-only Shared PC mode + on-command deletion (`Wipe All`) | `js/vault-crypto.js`, `js/candidate-vault.js`, `js/context-manager.js` |
| Local File Parsers | Pure browser extractors for `.docx` (`DecompressionStream`), `.pdf` (`FlateDecode`), `.csv` (formula-injection safe), and Official LinkedIn Profile PDF | `js/docx-extract.js`, `js/pdf-extract.js`, `js/csv-extract.js`, `js/profile-ingestor.js` |
| Career Engines & UI | 4-step skippable Guided Tour, Survey gate, 5-tab floating dock (`Your Profile`, `Helping Hand`, `Videos`, `Resources`, `Settings`), 6 deterministic engines + 14-letter framework | `index.html`, `js/app-shell.js`, `js/guided-app.js`, `js/engines/*.js`, `js/pilot-v1.js` |
| Optional `$0` AI Router | Disabled by default; supports Local Ollama (`127.0.0.1:11434`), Groq Free Tier, OpenRouter Free, and Google Gemini Free API with regex PII masking | `js/ai-router.js`, `js/ai-grounding.js`, `phase7-ai-router.test.mjs` |
| CSP & DOM Safety | Strict `style-src 'self'` (progress bars use semantic `<progress>`), zero `innerHTML`, zero inline `<script>` / `style` across all 5 HTML files | `vercel.json`, `tests/security-audit.test.mjs` |

## 3. Documentation & Publishing Pipeline (`Emplowise-Docs`)

| Script | Responsibility | Output |
| --- | --- | --- |
| `scripts/check_tokens.py` | Verifies hex and tagline parity between `brand-tokens.json`, `tokens.css`, and `BRAND_KIT.md` | Exit `0` gate |
| `generators/build_docx.py` | Compiles 7 canonical `.md` specs into styled `.docx` deliverables using `Outfit` + `Plus Jakarta Sans` + `#0F1916`/`#065F46` | `exports/*.docx` |
| `generators/build_pptx.py` | Parses 7 slides from `PITCH_DECK.md` into a `16:9` `.pptx` presentation with reverse/light covers and speaker notes | `exports/Emplowise-Pitch-Deck-2026.pptx` |
| `generators/build_all_docs.py` | Renders vector A4 PDFs, `.docx`, and `16:9` PDF pitch deck via PyMuPDF across all strategic & brand documents | `documents/{docx,pdf,pptx}/` |
| `generators/verify_office.py` | Validates OOXML structure, `< 500 KB` ceiling, embedded logos, zero raw Markdown leaks, and 7-slide deck margins | Exit `0` release gate |
