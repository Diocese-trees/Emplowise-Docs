# Emplowise Branding Guidelines 2026

> **Voice, evidence discipline, interface rules and governance** · *Emplowise HR Services · 2026 brand system · Source: `docs/brand-kit/BRANDING_GUIDELINES.md`*
>
> Defines how Emplowise sounds, what it is permitted to claim, how interfaces behave across mobile and desktop displays, and how EmploStart and Emplobot enforce editorial rigor.

## 1. Positioning & Dual-Audience Architecture

Emplowise is a remote HR operations department for growing startups and SMEs. It delivers structured monthly people management rather than isolated advice or bloated enterprise software. EmploStart sits alongside it as a permanently free, local-first career readiness application.

| Rank | Audience | What They Receive | Primary Surface |
| --- | --- | --- | --- |
| 1 | Founders & SME Leaders (`5–100+` staff) | Managed Payroll, Performance Management, Policy & Documentation, and Recruitment retainers | `https://emplowise.vercel.app/` (`/`, `/what-we-do`, `/why-emplowise`, `/free-hr-audit`) |
| 2 | Students, Job Seekers & Career Pivoters | Private browser workspace for CV analysis, LinkedIn SMO, and career planning at zero cost | `https://emplostart.vercel.app/` (`Survey`, `Profile`, `Tools`, `Helping Hand`, `Resources`, `Settings`) |

## 2. Verbal Identity & Editorial Copy Laws

All public web pages, generated documents, pitch slides, and Emplobot replies follow strict writing laws:

1. **Plain Corporate Clarity:** State concrete operational mechanisms in clear everyday words (salary sheets, signed contracts, written appraisals, structured interviews).
2. **Pricing Copy Law:** Never embed currency figures inside headline statements defining why pricing works by headcount. Quote specific PKR retainer bands only inside structured tier tables and calculator outputs.
3. **Banned Punctuation:** Zero em dashes (`\u2014`) and zero exclamation marks (`!`) anywhere in public HTML, Markdown deliverables, PDFs, DOCX files, PPTX slides, or Emplobot replies.
4. **Banned Buzzwords:** Reject filler words (`leverage`, `ecosystem`, `landscape`, `holistic`, `seamless`, `synergy`, `delve`, `game-changer`, `dynamic`, `passionate`, `results-driven`, `proven track record`).
5. **Product & Brand Naming Lock:** Always spell **Emplowise**, **EmploStart**, and **Emplobot**. Always display the four HR pillars as **Payroll**, **Performance Management**, **Policy & Documentation**, and **Recruitment**.
6. **Zero Tagline Lockups:** Never attach sub-taglines underneath logo graphics.

## 3. Evidence Discipline & Verification Boundary

Every operational claim maps to verifiable evidence in `config/emplowise.php`, `data/*.json`, or audited research studies (`Urban's Group AI-First Operations`, `US BLS` vs Pakistan cost spread). Unconfirmed client metrics, invented testimonials, and synthetic user counts are strictly prohibited.

| Tier | Source Type | Publication Policy |
| --- | --- | --- |
| 1 | Shipped repo functionality, automated PHPUnit/Node test counts, Playwright multi-viewport audits | Published directly as verified engineering & product capabilities |
| 2 | Published pricing retainers (`Starter`, `Business`, `Custom`) & service scope | Published in tier comparisons and `/what-we-do#cost-calculation` |
| 3 | Cited third-party research studies | Published with explicit study attribution in Research Findings & Pitch Deck |
| 4 | Internal verification markers & unconfirmed client stats | Restricted strictly to internal notes; stripped automatically before DOCX/PPTX/PDF export |

## 4. Scope Boundaries

Emplowise establishes and runs operational HR calendars across four core functions:
1. **Payroll:** Attendance & leave logs, salary sheets, overtime & deduction schedules, pay-slip prep.
2. **Performance Management:** Written KPI role scorecards, structured appraisals, PIPs, monthly executive reports.
3. **Policy & Documentation:** Employment contracts, company handbooks, SOPs, indexed employee dossiers, compliance checks.
4. **Recruitment:** Role scoping, CV screening, structured interviews, onboarding checklists, and included hiring capacity (`3` hires on Starter, `5–7` on Business).

Explicit boundary: Emplowise is an HR operations partner, not a law firm or statutory tax disbursement agent. Contract terms and hiring scope are confirmed in writing after the Free HR Audit.

## 5. Multi-Display Interface & Security Governance

Every interface across `Emplowise` and `EmploStart` obeys four technical guardrails:
1. **Strict CSP (`style-src 'self'`, `script-src 'self'`):** Zero inline `style="..."` attributes or inline event handlers in HTML or JavaScript; progress bars and spacing use semantic `<progress>` elements and stylesheet utility classes.
2. **Zero `innerHTML` DOM Injection:** Client scripts render exclusively via `document.createElement()` and `textContent`.
3. **5-Viewport Responsive Scaling:** Every page validates at `scrollWidth <= innerWidth` with accessible touch targets across compact Android (`360×800`), Android WebView (`412×915`), Tablet (`768×1024`), Chrome Laptop (`1366×768`), and Desktop Chrome (`1920×1080`).
4. **Browser-Local Privacy Default:** Zero passive visitor analytics or behavioral cookies on Emplowise (`"Emplowise does not collect data."`), and encrypted browser-only local storage plus PII redaction on EmploStart.
