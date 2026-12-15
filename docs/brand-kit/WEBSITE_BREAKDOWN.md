# Website Breakdown, 2026

> **Routes, partials, modules and delivery plumbing** · *Emplowise HR Services · Source: `docs/brand-kit/WEBSITE_BREAKDOWN.md`*
>
> Complete architectural map of `https://emplowise.vercel.app/` (`Emplowise-Website-Phase-I`): **18 rendered routes** (`17` indexed in `sitemap.xml` plus the `noindex` Pitch Deck), **10 permanent `301`/`308` convenience redirects**, Blade partials, interactive JS modules, and responsive scaling rules.

## 1. Sitemap and 18-Route Matrix

Every route renders through `App\Http\Controllers\SiteController`, passes `EmplowiseSeoAudit`, and compiles into static output via `php artisan emplowise:export-static`.

| URI | View | Purpose & Key Elements | Primary CTA |
| --- | --- | --- | --- |
| `/` | `pages/home` | Clean landing page with 10 rotating typed curiosity questions, blinking cursor, 4 connected HR pillars, Research Finding highlight, 3-step roadmap, and EmploStart spotlight | `Explore Emplowise` / `Book a call` |
| `/what-we-do` | `pages/what-we-do` | Four clickable HR pillars (`Payroll`, `Performance Management`, `Policy & Documentation`, `Recruitment`) rendered as 1-line horizontal wide cards with full detail drawer + interactive `#cost-calculation` estimator | `Full Detail` / `Book a call` |
| `/why-emplowise` | `pages/why-emplowise` | Wide pricing retainers (`Starter`, `Business`, `Custom` slider `PKR 40,000–120,000`), headcount pricing rationale, HR manager cost quote, and 5-day trial charter | `Negotiate Custom Tier` / `Free HR Audit` |
| `/what-we-are-building` | `pages/what-we-are-building` | Custom AI ERPs for SMEs showcasing 5 local AI-supported workflows (`Attendance Bot`, `Image Check-In Bot`, `Sales Performance Dashboard`, `Sales Tracker`, `Interview Tracker Bot`) | `Free HR Audit` |
| `/what-we-are` | `pages/what-we-are` | Company Story featuring Why Emplowise, How We Started, What We Do Different, and interactive video frame switcher (Founder, Co-Founders, Advisor messages) | `Meet the Team` |
| `/team` | `pages/team` | Corporate Hierarchy Map above a 4-member roster (`#10` Abdul Hadi, `#11` Muhammad Farooq, `#03` Umama Jamal, `#09` Muhammad Ali) with rotatable front/jersey football cards and top portrait sliders | `Join the Team` |
| `/testimonials` | `pages/testimonials` | Client feedback showcase paired with documented 30-day stabilization outcomes | `Book Audit` |
| `/our-partners` | `pages/our-partners` | Collaborator showcase (`Advegen` Branding, `Arch` Graphics, `Ark Media` Content Marketing) with crests, 4-pillar breakdowns, and carousel buttons | `Visit Collaborator` |
| `/partners-wanted` | `pages/partners-wanted` | Emplowise partnership target showcase featuring `Softiqo` (Software Partner) and collaboration criteria | `Contact Team` |
| `/emplostart` | `pages/emplostart` | Dedicated EmploStart product explainer with 3-platform preview screenshots (Desktop Dark, Web Light, Mobile AMOLED), 4-way matrix, 14-letter framework, and direct link to `https://emplostart.vercel.app/` | `Open in App` |
| `/docs` | `pages/docs` | Documentation hub ("The Why of Emplowise") serving 8 editable `.docx`/`.pptx` deliverables with in-browser reader modal, executive `TL;DR` toggles, and direct downloads | `View in Browser` / `Download` |
| `/faq` | `pages/faq` | Verified FAQ library with top-pinned sticky search bar, jump-to-search icon, category filter buttons, and direct Emplobot / Contact links | `Ask Emplobot` |
| `/contact` | `pages/contact` | Header + interactive `#contact-form` with query dropdown, dual CTA strip (`Cost Calculation` / `Free HR Audit`), and flippable Visiting Card revealing Founder contact details | `Send Inquiry` |
| `/free-hr-audit` | `pages/audit` | 4-step diagnostic intake wizard (`Contact`, `Operations`, `Schedule`, `Review`) backed by Web3Forms and `mailto:` fallback | `Submit Audit` |
| `/join-the-team` | `pages/join-the-team` | Linked footer-only candidate intake & resume role-fit matcher testing CV skills against open Emplowise tracks | `Test Resume & Role Fit` |
| `/pitch-deck` | `pages/pitch-deck` | 7-slide corporate investor & partner deck (`noindex, follow`) with matching `.pptx` download | `Play Deck` / `Download PPTX` |
| `/privacy` | `pages/legal` | Zero-tracking commitment (`"Emplowise does not collect data."`) and AI processing disclosure | `Accept Essentials` |
| `/terms` | `pages/legal` | Operational boundaries, retainer terms, and AI policy compliance | `Contact Legal` |

### Permanent Legacy & Convenience Redirects (`10` Total)

All 10 source paths synchronize across `routes/web.php`, `App\Console\Commands\ExportStatic::$redirects`, and `vercel.json` (enforced by `VercelConfigTest`):

| Source URI | Destination | Laravel | Static / Vercel |
| --- | --- | --- | --- |
| `/pricing` | `/why-emplowise` | `301` | `308` permanent |
| `/services` | `/what-we-do` | `301` | `308` permanent |
| `/our-story` | `/what-we-are` | `301` | `308` permanent |
| `/partners` | `/our-partners` | `301` | `308` permanent |
| `/resources` | `/docs` | `301` | `308` permanent |
| `/career-hub` | `/emplostart` | `301` | `308` permanent |
| `/student-hub` | `/emplostart` | `301` | `308` permanent |
| `/ai-automation` | `/what-we-are-building` | `301` | `308` permanent |
| `/company-profile` | `/what-we-are` | `301` | `308` permanent |
| `/portfolio` | `/what-we-do` | `301` | `308` permanent |

## 2. Layout, Partials & Navigation Architecture

| Component | File | Behavior |
| --- | --- | --- |
| Document Shell | `resources/views/layouts/app.blade.php` | Sets canonicals, JSON-LD schema, Light/Dark/AMOLED bootstrap hash, and `site.css` |
| Collapsible Sidebar | `resources/views/partials/header.blade.php` | Desktop sidebar (`Home`, `Services`, `Pricing`, `Where's AI?`, `Our Story`, `Team`, `Testimonials`, `Our Partners`, `Partners Wanted`, `EmploStart`, `Resources`, `FAQ`, `Contact`) with enlarged touch-friendly icons and zero horizontal overflow |
| Compact Footer Taper | `resources/views/partials/footer.blade.php` | Streamlined social, email, dial icons plus concise links (`Dial the Team`, `FAQ`, `What is EmploStart?`, `Support Us`, `Our Collaborators`, `Join the Team`, `Privacy Policy`, `Terms`, `AI Policy`) |
| Roman Emplobot Widget | `resources/views/partials/chat.blade.php` | Compact `340 × 440 px` architectural drawer with `COUNSEL` & `SETTINGS` tabs and `#chat-launcher` emblem hook |
| Consent Banner | `resources/views/partials/consent.blade.php` | Minimalist cookie banner (`id="consent"`) cleared automatically above/below `#chat-launcher` on mobile |

## 3. Multi-Display Responsive Rules & Security Posture

- **Zero Horizontal Overflow:** `base.css` and `pages.css` lock `html, body { overflow-x: clip; }`, clamp partner cards to `min(86vw, 340px)` on `<= 560px` screens, wrap `.docs-card` strings with `overflow-wrap: anywhere`, and fit `#chat-panel` inside `calc(100vw - 24px)` and `calc(100dvh - 5.25rem)`.
- **Cookie vs. Chatbot Layering:** CSS `:has(#consent:not([hidden]))` elevates `.chat-launcher--roman` cleanly above the mobile cookie card, while `#chat-panel` carries `z-index: 115` so opened conversations never sit behind undismissed consent banners.
- **CSP Enforcement:** Strict `script-src 'self'` (plus single theme hash), `style-src 'self'` (zero inline `style="..."`), `connect-src 'self' https://api.web3forms.com https://api.groq.com`, verified by `SecurityHeadersTest` and `ExportStaticTest`.
