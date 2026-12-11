# Emplowise Playbook Analysis, Upgraded Copy Scripts & Sitemap Merge Plan (2026)

> **Status:** Audit & Copy Upgrade Complete — **Website implementation held pending owner section sign-off.**  
> **Sources Audited:**
> 1. *Emplowise Master Playbook & Website Blueprint* (7 pp.)
> 2. *Emplowise Website Plan (14-Page Sitemap)* (4 pp.)
> 3. *Emplowise Copywriting Playbook* (5 pp.)
> 4. Live codebase & Brand Kit 2026 documentation (`config/emplowise.php`, `DESIGN.md`, `public/css/tokens.css`, `docs/brand-kit/*`).

---

## PART I — Audit of the Three Uploaded Playbook PDFs

### 1. PDF 1: *Emplowise Master Playbook & Website Blueprint* (7 pp.)
- **What works well:**
  - Crisp founder-pain diagnosis (*WhatsApp attendance chasing, 10-tool 9-to-5 HR hire bloat, meeting drag*).
  - Strong core rules: *Understand Before Strategically Managing*, *Cost Saving, Not Cost Cutting*, *Everything in Writing*, and *Karachi, Pakistan* without street address leakage.
  - Honest internal risk catch: flagging why boasting publicly about "bypassing management" triggers middle-manager sabotage, why a 5-Day Trial needs a hard stop on Day 5, and why `"zero data collection"` must distinguish passive tracking from voluntary form inputs.
- **Gaps & Conflicts Found:**
  1. **Internal vs. External Tone Mix-Up:** Section 5 (*Machiavellian Breakdown*, *"Hostage Power"*) and dense Latin labels (*Ordo*, *Disciplina*, *Gravitas*, *Aequitas*) are sharp internal CEO coaching frameworks, but putting Machiavellian or Latin jargon onto SME service cards conflicts with the plain-English requirement.
  2. **Commercial Model Drift:** Does not yet reflect the locked 2026 package terms (`Starter PKR 40,000` with **3 recruitments**, `Business PKR 75,000` with **5–7 recruitments**, and `Custom Retainer PKR 40,000–120,000` interactive slider) or the pivot to **affordable Custom AI ERPs**.
  3. **Leadership Squad Drift:** Does not reflect the active 4-jersey leadership squad (`#10 Abdul Hadi`, `#07 Muhammad Farooq`, `#08 Umama Jamal`, `#01 Muhammad Ali`).
  4. **Editorial Tagline Alignment:** Uses *"Helping SMEs & Startups manage their resources, talent, and prospects strategically"* while older Brand Kit docs used *"Clarity Built on Structure"*. Resolved below: use the strategic SME tagline in editorial copy/hero and keep **zero taglines attached to logo lockups**.

### 2. PDF 2: *Emplowise Website Plan (14-Page Sitemap)* (4 pp.)
- **What works well:**
  - Strong 60-second CEO scan test (*Who owns execution? How safe is the first step? Are the rules written down?*).
  - High-trust conversion UX: **TL;DR Terms & Services open by default** with a Full Terms toggle right at scheduling/audit intake, plus explicit **Zero Passive Tracking** disclosure.
  - Strict `EmploStart` camel-case spelling and placeholder elimination (`Test Your Firm` → `Firm Cost & Ops Check`).
- **Gaps & Conflicts Found:**
  1. **Severe Sidebar & Nav Bloat Regression:** 7 primary header links + 6 utility links (14 standalone routes) reintroduces the multi-page maze the site intentionally replaced with a **4-link uncluttered sidebar** (`Home`, `Services`, `Pricing`, `Team` + `Free HR Audit` CTA).
  2. **Premature Empty Pages:** Dedicated `/help-us-help-you` (case studies) and standalone `/training` risk shipping thin or placeholder content because verified client case studies are not yet cleared for public release and EmploStart training tracks live most naturally inside `/emplostart`.
  3. **Duplicate Intake / Check Paths:** Separating `/firm-cost-ops-check`, `/free-hr-audit`, and a `/contact` form creates competing primary actions instead of one crisp funnel.
  4. **Redundant Redirected Pages:** `/company-profile` and `/portfolio` were already consolidated via `301` redirects into `/what-we-are` and `/what-we-do` while preserving their downloadable `.docx` deliverables in `/docs`.

### 3. PDF 3: *Emplowise Copywriting Playbook* (5 pp.)
- **What works well:**
  - **Three-Beat Persuasion Sequence:** *Beat 1 (Diagnose the leak) → Beat 2 (Show the written mechanism) → Beat 3 (One clear next step)*.
  - Effective buzzword ban (*synergy, seamless, holistic, ecosystem, leverage, game-changer*) and 7-point Pre-Publish QA gate.
- **Gaps & Conflicts Found:**
  1. **Executive Jargon vs. Layman Readability:** Rules push terms like *Diagnostic Gap Map*, *Role Fit Calibration*, *Progressive Accountability*, and *Contingency & Continuity Protocol* directly into buyer copy. **Upgrade:** State the plain-English action *first*, then optionally name the formal deliverable (*e.g., "Spot where attendance and payroll leak — a written gap map"*).
  2. **Internal Method Branding Leakage:** Keep `"Advegen Three-Beat Method"` as an *internal copywriting handbook label*; buyer-facing HTML should speak directly as Emplowise.
  3. **Missing Surface Scripts:** Only Blocks A–C existed; scripts were missing for Plain-English Services, Non-Negotiable Pricing + 40k–120k Slider + 5-Day Trial Charter, Custom AI ERPs, 4-Jersey Team Squad, `Firm Cost & Ops Check`, Contact TL;DR, and the Groq AI Assistant (`English / Roman Urdu / Urdu`).

---

## PART II — Upgraded Playbook Copy & Written Scripts (v2.0)

### Core Verbal Standards (Merged & Audited)
1. **Three-Beat Page Rhythm (Internal Doctrine):** Every primary page opens with **(1) The Operational Leak** the founder feels today, **(2) The Written Fix & Named Owner**, and **(3) One Single Next Step** (`Free HR Audit` → optional `5-Day Written Trial`).
2. **Layman-First Translation Rule:** Never make a busy SME owner decode consulting jargon. Use clear words (*hiring, payroll, leave, written contracts, firing fairly*) first; put formal governance labels only as deliverable names.
3. **Banned Words & Punctuation (CI Enforced):** Never use `synergy`, `seamless`, `holistic`, `ecosystem`, `leverage`, `game-changer`, exclamation marks, or em dashes (`—` / `--`) in `config/emplowise.php` public copy.
4. **Honesty & Legal Guardrails:**
   - Location: **`Karachi, Pakistan`** only (zero street address or postal code).
   - No invented client logos, savings percentages, or placement stats.
   - AI is framed honestly: affordable **Custom AI ERPs** built for SMEs + behind-the-scenes speed, with human accountability on contracts and people calls.
   - Privacy: zero passive tracking cookies, ad pixels, or analytics before consent; form data is used strictly to schedule the requested audit/trial.

---

### Ready-to-Deploy Copy Scripts (Blocks A–J)

#### Block A — Home Hero & 9-to-5 HR Contrast
- **Headline:** *Strategically manage your resources, talent, and prospects.*
- **Subheadline:** *Helping SMEs and Startups manage their resources, talent, and prospects strategically. Emplowise gives founders a full remote HR team that sets clear rules, handles hiring and payroll, and prepares your business to grow.*
- **9-to-5 HR Contrast (3 concise lines):**
  - *A single 9-to-5 HR hire costs a full salary, needs training across scattered software tools, and stalls when absent.*
  - *Emplowise gives you a coordinated remote team from Day 1, backed by written agreements, predictable pricing, and backup plans when things get rough.*
  - *Cost saving, not cost cutting: we remove role overlap and wasted admin without weakening the staff who generate revenue.*
- **Primary CTA:** `Book Your Free HR Audit` (*1 meeting + free gap map, with an option for a scoped 5-day trial that stops cleanly on Day 5*).

#### Block B — Plain-Language Service Pillars & 14 Services
- **Pillar 01 — Hiring, Onboarding & Daily Basics**
  - *What it fixes in plain terms:* Stop losing track of staff attendance, late offer letters, and messy WhatsApp approvals.
  - *Services:* Payroll run prep; Leave & attendance tracking; Day-one employee onboarding; Clean staff records & contracts.
- **Pillar 02 — Team Performance & Difficult Staff**
  - *What it fixes in plain terms:* Put the right person in the right seat, coach managers to review fairly, and handle problem staff with written steps instead of guesswork.
  - *Services:* Performance reviews & role fit; Fair conflict & warning steps; Company health & team checks; Monthly leadership reports.
- **Pillar 03 — Written Rules, Hiring & Compliance**
  - *What it fixes in plain terms:* Clear company rules that fit Pakistan SMEs, steady hiring, and ongoing advice direct to the founder.
  - *Services:* Clear company policies & SOPs; Local labour rule checks; Direct founder HR advice; End-to-end staff recruitment; Specialist consultant input; Dedicated HR lead.

#### Block C — Pricing Retainers & 5-Day Trial Charter
- **Headline:** *Fixed retainers. Clear hiring quotas. No surprise billing.*
- **Starter — `PKR 40,000 / month` (Non-Negotiable)** · *Up to 20 employees · **3 recruitments included*** · Best for early startups needing real hiring, clean records, and payroll discipline without hiring full-time HR.
- **Business — `PKR 75,000 / month` (Non-Negotiable · Popular)** · *Up to 50 employees · **5–7 recruitments included*** · Best for growing SMEs running structured reviews, company SOPs, and steady hiring.
- **Custom Retainer — `PKR 40,000 – 120,000 / month` (Interactive Slider)** · Scales across **3 to 10+ recruitments**, custom headcount scope, and **Custom AI ERP** setup.
- **Optional Entry Path — 1 Meeting + Free Audit → 5-Day Written Trial Charter:**
  1. *Day 0 (1 Meeting + Free Audit):* Review your current headcount, hiring bottlenecks, and payroll/policy gaps. Deliver a 1-page written gap map.
  2. *Days 1–5 (Scoped 5-Day Trial):* Execute a defined micro-scope from a signed 1-page charter (e.g., clean staff register, attendance rules, and priority hiring brief).
  3. *Day 5 Hard Stop:* Trial ends cleanly at Day 5. Continue onto a monthly retainer only if the written output proves its value.

#### Block D — Custom AI ERPs That Fit SME Budgets (`/what-we-are-building`)
- **Headline:** *Custom AI ERPs without the enterprise price tag.*
- **Body:** *Off-the-shelf ERPs charge steep per-seat fees for features Pakistani SMEs never open, while cheap spreadsheets break at 25 staff. Emplowise designs lean, custom AI-assisted ERP workflows tailored to how your business actually tracks attendance, payroll inputs, approvals, and hiring—paired with human HR governance so automation speeds up admin while leadership decisions stay human.*

#### Block E — Leadership Lineup (4-Jersey Squad) & Governance Philosophy
- **Lineup:**
  - `#10` **Abdul Hadi** — *Founder · Strategic Marketer & Project Lead*
  - `#07` **Muhammad Farooq** — *Co-Founder · Managing Director & Drafting*
  - `#08` **Umama Jamal** — *Co-Founder · Managing Director & Research*
  - `#01` **Muhammad Ali** — *Coach & Advisor · Brand Manager & Product Designer*
- **Governance Strip (Order Before Scale):** *Sustainable growth relies on clear authority (`who owns what`), repeatable routines, calm execution under load, and written fairness for both founder and staff.* *(Keep Latin terms `Ordo / Disciplina / Aequitas` purely optional on the `/what-we-are` story section—never on service cards.)*

#### Block F — Firm Cost & Ops Check (60-Second Self-Check Script)
- **Headline:** *Spot where time and payroll slip in 60 seconds.*
- **Prompt Checks (No Signup Required):**
  1. *Do payroll changes still arrive over WhatsApp screenshots?*
  2. *Does every leave request or staff dispute escalate straight to the founder?*
  3. *Are offer letters, attendance cut-offs, and warning steps written down?*
  4. *Are you paying a senior HR salary (or external fees) for inconsistent hiring?*
- **Result Action:** *Routes straight into the Free HR Audit with your selected pain points pre-checked—zero email gate required to view the checklist.*

#### Block G — Contact, Karachi Anchor & TL;DR Terms Script
- **Location:** `Karachi, Pakistan` *(Remote delivery nationwide; zero street address published)*.
- **Direct Line:** `hello@emplowise.com` · Reply within one business day (Mon–Fri, 9:00–18:00 PKT) · Clean social channels.
- **Default-Open TL;DR Terms Box (Above/Beside Full Terms Link):**
  - *1. What starts free:* 1 meeting + written gap map from your Free HR Audit.
  - *2. 5-Day Trial rule:* Any 5-day trial runs under a 1-page written charter and ends cleanly on Day 5 unless a retainer is signed.
  - *3. Fixed retainers:* Starter (`PKR 40k`, 3 hires) and Business (`PKR 75k`, 5–7 hires) are fixed; Custom scales `PKR 40k–120k`.
  - *4. Boundaries:* Emplowise runs HR operations, drafting, and advisory; it is not a law firm and does not take board authority.
  - *5. Zero passive tracking:* No ad pixels or passive tracking run on this site; details you send voluntarily are used only to respond and schedule your audit.

#### Block H — `Ask Emplowise` Groq AI & Bilingual Script Guardrails
- **Architecture:** Compact `38px` pill powered by Groq Free Tier (`llama-3.3-70b-versatile` / `llama-3.1-8b-instant`) with deterministic local fallback on static GitHub Pages / Vercel previews.
- **Language Support:** English, Urdu (`اردو`), and Roman Urdu (`tankhwa`, `chutti`, `hazri`, `bharti`, `qeemat`, `masla`).
- **Script Guardrails:** Max 4 lines (~45 words), direct answer with confirmed PKR pricing, recruitment counts, Custom AI ERP scope, or direct route link (`/what-we-do`, `/why-emplowise`, `/free-hr-audit`). Zero unverified promises.

#### Block I — `EmploStart` & Training Track (`/emplostart`)
- **Surface Rule:** `#EDF5F1` Sage Mist highlight cards on `#FAF9F6` Warm Alabaster ground. Spell strictly `EmploStart`.
- **Merged Training Block:** All practitioner-led workplace readiness and upskilling modules built by Emplowise live as a dedicated section inside `/emplostart` (*"Built by Emplowise practitioners for EmploStart learners"*), keeping career resources unified without adding an empty `/training` sidebar item.

#### Block J — 4-Part Turnaround Case Study Template *(Gated Until Written Sign-Off)*
- **Rule:** Publish **zero** case studies until a real client signs off on facts/redacted summary. When approved, enforce strictly:
  1. `Client Situation / Bottleneck` *(e.g., 28-person Karachi team, informal attendance)*
  2. `Gap Found` *(what the audit surfaced in writing)*
  3. `Written Fix Installed` *(policies, payroll calendar, hiring tracker)*
  4. `Verified Outcome` *(only client-confirmed facts, never invented percentages)*

---

## PART III — Repository Documentation Audit & Upgrades Executed

Every Brand Kit and technical Markdown source in `docs/` and `docs/brand-kit/` plus the Office builders in `tools/brand-kit/` were audited against the live repository state (`b1886ac`):

| File Audited | Key Drift Found | Upgrade Applied |
| :--- | :--- | :--- |
| `docs/brand-kit/BRAND_KIT.md` | Claimed "SVG gap / no SVG logo", `--grad-teal` contrast bug, Montserrat font, and 8 legacy swatches (`#0D9488`, `#F0F9F9`) | Updated to shipped 2026 tokens (`#FAF9F6`, `#FFFFFF`, `#F2EFE9`, `#E2DFD7`, `#081B3E`, `#065F46`, `#047857`, `#EDF5F1`), `Outfit` + `Plus Jakarta Sans`, 11 `.svg` vector masters, editorial tagline separation rule |
| `docs/brand-kit/BRANDING_GUIDELINES.md` | Missing 3-Beat Method, layman-first translation discipline, 5-day trial charter rule, Karachi-only & zero-tracking rules | Added upgraded verbal framework, layman translation standards, 5-day trial charter bounds, Karachi location standard |
| `docs/brand-kit/COMPANY_PROFILE.md` | Old team hierarchy (Muhammad Ali as Founder instead of squad `#10/#07/#08/#01`), old Enterprise `50+` pricing instead of Custom `40k–120k` slider + `3` / `5–7` recruitments, old `/company-profile` route | Synced squad numbers/roles, non-negotiable `40k`/`75k` recruitment counts + `40k–120k` Custom slider, Custom AI ERPs, and `/what-we-are` canonical path |
| `docs/brand-kit/PORTFOLIO.md` | Cited `15 routes`, `50 tests`, active `/portfolio` & `/company-profile`, and missed Groq free-tier assistant, collapsible sidebar, Vite + GSAP 3, Custom AI ERPs | Updated to live verified counts (**13 rendered routes / 12 sitemap routes**, **57 tests / 892 assertions**), added Groq translation assistant, collapsible sidebar, pricing slider, Vite/GSAP, and 4-part case study proof gate |
| `docs/brand-kit/PITCH_DECK.md` & `tools/brand-kit/build-pptx.py` | `build-pptx.py` pointed to missing `logo-primary-375.png`, hardcoded old teal hexes/Montserrat and old `Enterprise 50+` / `Phase III AI automation` tables | Fixed image path to `logo-primary.png`, updated 2026 palette/Outfit typography, synced Slide 04/07/08 & speaker notes to `40k/75k/40k–120k` + `Custom AI ERPs` + 5-day trial |
| `docs/brand-kit/WEBSITE_BREAKDOWN.md` | Listed 15 active routes including `/company-profile` and `/portfolio`, Alibaba-only AI doc, missed `pricing.js` & `motion.js` | Updated route table to 12 sitemap + 1 noindex + 7 `301` redirects, slim 4-link sidebar nav, `pricing.js`, `motion.js`, and `GroqClient` |
| `docs/brand-kit/TOOL_STACK.md` | Cited 50 tests, PNG-only logo ledger item, Alibaba-only AI stack | Synced to 57 tests, SVG vector masters shipped, `GroqClient` free tier + English/Urdu/Roman Urdu translation, `pricing.js`, Vite + GSAP 3 |
| `docs/brand-kit/README.md` | Cited Montserrat, `/company-profile` & `/portfolio` active routes | Updated fonts, routes, and Open Evidence Ledger notes |
| `docs/GROQ_ASSISTANT_PLAN.md` | Listed outdated `Enterprise Custom 50+` tier summary | Updated to `Starter (3 recruitments)`, `Business (5–7 recruitments)`, `Custom 40k–120k` slider, Custom AI ERPs |
| `docs/STATIC_HOSTING.md` | Said 15 public pages and 18-intent chat only | Updated to 13 rendered pages (12 indexed + `noindex` deck) + 7 static redirects + bilingual fallback |
| `tools/brand-kit/build-docx.py` | Referenced missing `logo-primary-375.png`, old `#0D9488`/`#F0F9F9` palette, and `Montserrat` | Updated to `logo-primary.png`, 2026 Brand Kit palette (`#081B3E`, `#065F46`, `#047857`, `#FAF9F6`, `#F2EFE9`, `#E2DFD7`), `Outfit` + `Plus Jakarta Sans`, rebuilt & verified all 7 DOCX + 1 PPTX |

---

## PART IV — Uncluttered Sitemap Merge Blueprint (For Your Selection)

To honor all valuable workflows from the 3 Playbooks **without cluttering the sidebar**, every capability fits cleanly inside the **4-link sidebar + 1 CTA** structure (`Home`, `Services`, `Pricing`, `Team` + `Free HR Audit`) plus footer/contextual links:

| Sidebar Slot | Route | What Lives Here (From Playbooks + Live Site) | Optional Sections to Toggle In/Out |
| :--- | :--- | :--- | :--- |
| **1. Home** | `/` | Hero (strategic SME tagline) + 3 Pillars preview | **[Pick]** Add compact *Single 9-to-5 HR Hire vs. Emplowise* 3-bullet contrast strip + *1 Meeting + Free Audit → 5-Day Trial* note |
| **2. Services** | `/what-we-do` | 4-stage method (`Assess → Identify → Improve → Review`) + 14 plain-language services | **[Pick]** Add `/what-we-are-building` **Custom AI ERPs** banner + 4-part Case Study slot (kept hidden/gated until signed client proof exists) |
| **3. Pricing** | `/why-emplowise` | `Starter` (PKR 40k, 3 hires), `Business` (PKR 75k, 5–7 hires), `Custom Slider` (PKR 40k–120k) + Comparison | **[Pick]** Add **5-Day Written Trial Charter** breakdown + **60-Second Firm Cost & Ops Check** interactive pre-check |
| **4. Team** | `/what-we-are` | 4-Jersey Squad (`#10 Hadi`, `#07 Farooq`, `#08 Jamal`, `#01 Ali`) + Story (`Emplow + Wise`) | **[Pick]** Include concise *Order Before Scale* philosophy block here (consolidating `/about-us` + `/meet-the-team` cleanly) |
| **CTA Button** | `/free-hr-audit` | 4-step Free HR Audit wizard + scheduling + zero passive tracking | **[Pick]** Embed the **Default-Open TL;DR Terms & Services** box (with Full Terms toggle) right beside scheduling |
| **Footer / Hub Links** | `/emplostart`, `/what-we-are-building`, `/contact`, `/faq`, `/docs`, `/privacy`, `/terms` | `EmploStart` hub (+ merged *Training* section), `Custom AI ERPs`, `Karachi, Pakistan` direct contact + TL;DR Terms, Zero-Tracking Privacy Policy | **[Pick]** Confirm whether `/contact` gets TL;DR Terms open by default alongside `/free-hr-audit` |

> **Ready for Phase 2:** Pick which `[Pick]` items above you want included, and we will apply them cleanly to the live codebase without expanding the 4-link sidebar.
