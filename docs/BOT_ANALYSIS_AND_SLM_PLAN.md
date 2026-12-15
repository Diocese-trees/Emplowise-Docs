# Emplowise Deterministic SLM Bot — Deep Audit, Dice Logic Strategy & Future Roadmap

> **Context:** This blueprint documents the **Emplobot** deterministic Sorensen-Dice pillar engine + `emplowise-bot-master-dataset.csv` using Emplowise's **4 HR Content Pillars** (`Payroll`, `Performance Management`, `Policy & Documentation`, `Recruitment`), strict editorial copy laws, and optional browser-only Groq Free API integration.

---

## 1. Deep Audit of Uploaded Bot Files

### What Works Well
- **Multi-Persona Graph (`All`, `CEO`, `HR_Ops_Manager`, `Employee`)**: Separates buyer ROI from day-to-day Ops and employee queries rather than forcing one generic FAQ list.
- **Zero-Dead-End Flow**: Every node supplies an `ai_conversational_prefix`, direct `bot_answer`, `engagement_hook`, and `next_record_ids` quick-reply buttons.
- **Deterministic Fail-Safes**: Includes explicit nodes for empty/garbage input (`FAIL_EMPTY_OR_GARBAGE`), repeated-loop escalation (`FAIL_RATE_LIMIT_REPEAT`), out-of-scope redirects (`FAIL_OUT_OF_SCOPE`), and lead slot capture (`FAIL_SLOT_CAPTURE_LEAD`).

### Critical Gaps & Misalignments Caught
| Severity | Finding in Uploaded Files | Fix Applied in Upgraded Build |
| :--- | :--- | :--- |
| **Critical** | **Conflicting USD pricing & pilot offer**: `FAQ_TIERS`, `FAQ_PEPM_TRAP`, and `FAQ_PILOT_START` quote `$1,000–$4,500/mo` and `"2-4 week paid pilot"`, directly contradicting Emplowise's live published retainers (`Starter PKR 40,000` + 3 recruitments, `Business PKR 75,000` + 5–7 recruitments, `Custom PKR 40,000–120,000` slider) and the **1 Meeting + Free HR Audit → Optional 5-Day Trial (hard stop Day 5)** funnel. | Rewrote pricing, pilot, and SLA nodes around **PKR 40k / PKR 75k / PKR 40k–120k**, fixed recruitment quotas, and the **5-Day Written Trial Charter**. Retained global USD salary math (`$127k–$200k US HR manager`) strictly as comparative context. |
| **High** | **12+ Unfilled `[AGENT_FILL...]` Placeholders**: Routes like `/for-ceos`, `/services/ai-erp`, `/team`, founder bios, and support email were placeholders. | Resolved **every** placeholder to real live routes (`/`, `/what-we-do`, `/why-emplowise`, `/what-we-are-building`, `/what-we-are`, `/team`, `/emplostart`, `/docs`, `/faq`, `/contact`, `/free-hr-audit`), real squad (`#10 Abdul Hadi`, `#11 Muhammad Farooq`, `#03 Umama Jamal`, `#09 Muhammad Ali`), and `hello@emplowise.com` (`Karachi, Pakistan`). |
| **High** | **Missing Fuzzy / SLM Language Handling**: Exact substring/boundary regex fails on natural typos (`recrutment`, `attendnce`, `frational`, `karach`, `erps`) and short natural phrasing. | Added **Sørensen-Dice Bigram Similarity** (`0.0–1.0`) combined with weighted exact/phrase keywords, Roman Urdu/Urdu normalization, negative-keyword exclusions, and persona/pillar context boosting. |
| **Medium** | **Third-Party Software Overreach & Tone Drift**: Uploaded ERP nodes pitched external vendors (`Inovexa`, `Softr`, `PayPeople`) as Emplowise's own product and framed `ROUTE_EMP_MENU` around an unshipped employee payslip login. | Reframed AI/ERP nodes to **Emplowise's Affordable Custom AI ERPs (`/what-we-are-building`)** and market research benchmarks (`Karachi AI Garage`, `Pakistan IT Exports`). Redirected candidate/employee queries transparently to **EmploStart (`/emplostart`)** and client policy context without inventing software logins. |
| **Medium** | **Banned Words & Long Answer Walls**: Contained `"synergy"` citations and 60-word paragraphs that overflow mobile chat bubbles. | Enforced `enforceCopyLaws()` (`2–4` short lines max, zero em dashes, zero exclamation marks, zero banned words) and clickable inline route links. |

---

## 2. Strategic Plan: Making Zero-API Chat Feel Like an SLM (Dice + Pillar Architecture)

### Layer 1 — Pre-Router Sanitisation & Guardrails
1. Strip noise, normalize case/whitespace, cap length at `500` chars.
2. **Empty / Symbol Guard**: `< 2` alphanumeric chars → `FAIL_EMPTY_OR_GARBAGE`.
3. **Repeat Loop Guard**: Same normalized text 3× in recent session or spam bursts → `FAIL_RATE_LIMIT_REPEAT` offering direct contact (`/contact` or `/free-hr-audit`).
4. **Lead Slot Detection**: Detects work email (`@`) + team/headcount intent → `FAIL_SLOT_CAPTURE_LEAD` (confirms details and deep-links straight to `/free-hr-audit` or `hello@emplowise.com`).

### Layer 2 — Hybrid Dice + Multi-Signal Scoring Formula
Every candidate node $n$ is scored across normalized user input $q$ (post English / Roman Urdu / Urdu dictionary expansion):

$$\text{Score}(q, n) = K_{\text{exact}}(q, n) + W_{\text{dice}} \cdot \max_{t \in T_n} \text{Dice}_2(q, t) + B_{\text{persona}} + B_{\text{continuity}} - P_{\text{negative}}(q, n) + \frac{\text{priority}_n}{20}$$

- **Exact & Phrase Keyword Score ($K_{\text{exact}}$)**: Word-boundary match on `primary_keywords` (`+10`) and `synonym_keywords` (`+5`). Multi-word phrases receive an extra `+4` boost.
- **Sørensen-Dice Bigram Similarity ($\text{Dice}_2$)**: Computes character bigram overlap $\frac{2|B_A \cap B_B|}{|B_A| + |B_B|}$ between every query token/n-gram and candidate terms in `primary_keywords`, `synonym_keywords`, and `sample_user_queries`. Triggers smooth fuzzy points (`up to +12`) for typos like `"salry"`, `"recrutment"`, `"attndance"`, `"quiting"`, `"karach"`.
- **Negative Disqualification ($P_{\text{negative}}$)**: `-25` penalty if any token in `negative_keywords` appears (prevents `pepm` vs `tier`, `payroll` vs `welcome`, etc. collisions).
- **Session Persona Memory ($B_{\text{persona}}$)**: `+8` boost when active persona (`CEO`, `HR_Ops_Manager`, `Employee`) matches `persona_target`.
- **Continuity Bonus ($B_{\text{continuity}}$)**: `+6` boost if candidate `record_id` appears in the previous node's `next_record_ids`.
- **Fallback Confidence Floor**: If top score `< 8.5`, never hallucinate — route cleanly to `FAIL_UNKNOWN_QUERY` (or `FAIL_OUT_OF_SCOPE` when off-topic tokens match).

### Layer 3 — SLM-Style Response Synthesis
- **Natural Cadence**: Proportional typing pause (`420ms–820ms`) before rendering.
- **Conversational Prefix + Answer + Hook**: Displays a subtle muted `ai_conversational_prefix`, the concise layman-first `bot_answer` with clickable Emplowise routes, an italicized `engagement_hook`, and up to **3–4 clickable `next_record_ids` chips** plus a subtle **page link chip** (`Read on site →`).
- **Backwards Compatibility**: Preserves Emplowise's 18 canonical fallback intents and server/browser test parity (`SiteAndApiTest` & `tools/parity/check-chat-routing.mjs`).

---

## 3. Data You Can Supply to Expand the Library Next

Right now the upgraded CSV (`docs/bot/emplowise-bot-master-dataset.csv`) holds **66 curated nodes** (upgrading all 62 uploaded nodes + adding `PILLAR_01_PAYROLL`, `PILLAR_02_PERFORMANCE`, `PILLAR_03_POLICY`, and `ERP_CUSTOM_AI`). To take the SLM bot from MVP coverage to full-scale SME intelligence without needing paid API tokens, these additions from you will immediately sharpen accuracy:
1. **Top 15 Real WhatsApp / Prospect Questions**: Exact raw messages founders have sent you (including typos and Roman Urdu phrasing) to strengthen `sample_user_queries`.
2. **2–3 Anonymised Client Mini-Turnarounds**: Real `Bottleneck → Gap Found → Written Fix Installed → Outcome` examples with written client clearance.
3. **5-Day Trial Charter Micro-Scopes**: Examples of what Emplowise actually delivers on Days 1–5 for a 15-person vs. 40-person firm.
4. **Custom AI ERP Example Workflows**: 3 specific SME pain workflows you automate (e.g., geo-fenced shift attendance, auto payroll deduction sheet, onboarding doc tracker) with realistic turnaround times.

---

## 4. Future Plan (From Deterministic SLM to Hybrid SLM + Groq Inference)

| Phase | Capability | How It Builds on This Release |
| :--- | :--- | :--- |
| **Phase 1 (Live Now)** | **Zero-API Deterministic SLM** | Runs 100% locally in `public/js/chat.js` and `EmplowiseAssistant.php` using the 66-node dataset, Dice similarity, Roman Urdu dictionary, and persona/continuity memory at `$0` API cost. |
| **Phase 2 (Groq Free-Tier Activation)** | **Retrieval-Grounded Hybrid Routing** | Enable `GROQ_API_KEY` (`llama-3.3-70b-versatile` / `llama-3.1-8b-instant`). Instead of relying on static system prompt snippets alone, inject the **top-2 Dice-matched CSV nodes** dynamically as RAG context into `EmplowiseAssistant::systemPrompt()`. |
| **Phase 3 (Audit Funnel Automation)** | **Interactive In-Chat Slot Capture & Webhook** | Convert `FAIL_SLOT_CAPTURE_LEAD` into a 2-step inline form inside chat that posts headcount + email straight to `POST /api/audit` (or Web3Forms on static hosting) and issues an `EMP-YYMMDD-XXXX` booking reference. |
| **Phase 4 (EmploStart Bridge)** | **Shared Vocabulary Across Sites** | Sync `DEF_*` and `EMP_*` nodes with the standalone `EmploStart` repo so career users inside EmploStart can launch scoped SME referrals back to Emplowise cleanly. |

---

## 5. EmploBot v2 Architecture Upgrade (Query-First UX, Zero Boxes, QA Tested)

In response to UX feedback (*text-heavy bubbles, too many buttons, boxed page pills instead of inline links*):
- **Removed Dual Button Overload**: Removed the secondary `#chat-quick` bar from `chat.blade.php`; compacted header actions and follow-up suggestions into ultra-small `21–22px` micro controls (`max 2–3` chips).
- **Query Processing Engine (`processQuery` in `public/js/chat.js`)**: Replaced static prefix/hook walls with live entity extraction (headcount numbers, monthly hire counts, all 4 HR pillars `Payroll`, `Performance Management`, `Policy & Documentation`, `Recruitment`, Pitch Deck, Cost Calculator, Case Studies, EmploStart, zero-data privacy) synthesizing concise `<= 34`-word corporate answers under a crisp `"Processing query..."` indicator.
- **Inline Links in Text (Zero Link Boxes)**: Eliminated `.msg-site-link` bordered pills; `[Label]` markdown-links to internal routes render inline within reply sentences (`<a class="chat-inline-link">`).
- **Automated JS QA Harness (`tests/js/emplobot_qa.mjs`)**: Verifies 24+ natural, typo/Dice, numeric headcount, Roman Urdu, privacy, and fail-safe queries while preserving 100% Laravel API & `SiteAndApiTest` KB parity.

---

## 6. 2026 Roman Architecture, Copy Laws & Dedicated Settings Update
- **Roman Cornice Architecture:** `Emplobot` renders inside a compact `340 × 440 px` (clamped on mobile) stepped `4 px` container with a `#090E0C` Obsidian header, `2 px` `#065F46` border, fluted side pilasters, and a hexagonal emblem launcher (`Ask Emplobot`) that elevates cleanly above mobile cookie banners.
- **COUNSEL & SETTINGS Tabs:** Users switch seamlessly between `COUNSEL` (concise `2–4` line structured answers with inline clickable links) and `SETTINGS` (AI Intelligence toggle as a first-class feature, Primary HR Pillar Focus selector across `Payroll`, `Performance Management`, `Policy & Documentation`, `Recruitment`, reply clarity line cap, and browser-only `sessionStorage` Groq Free API key controls).
- **Strict Copy Law & Pillar Fallback:** All AI and deterministic replies pass through `enforceCopyLaws()` (removing em dashes, exclamation marks, and banned buzzwords) and fall back to clarifying Content Pillar diagnostic questions when a query sits outside local dataset nodes.
