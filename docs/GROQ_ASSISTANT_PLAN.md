# Emplowise Free Groq API & Grounded Translation Plan

> **Goal:** Power the compact `Ask Emplowise` widget with a **free Groq API key** (`console.groq.com`), grounded strictly in Emplowise's verified **FAQs**, **Documentation**, and **Staff Expertise**, plus a **translation layer** for English, Roman Urdu, and Urdu queries.

---

## 1. Why Groq Free Tier

- **Zero fixed cost**: Groq's free developer tier supports fast inference on `llama-3.3-70b-versatile` (primary) and `llama-3.1-8b-instant` (fallback) via an OpenAI-compatible API (`https://api.groq.com/openai/v1/chat/completions`).
- **Automatic failover**: If `GROQ_API_KEY` is omitted, rate-limited, or offline, `App\Services\EmplowiseAssistant` transparently falls back to `AlibabaCloudClient` (if configured) or deterministic local rules (`source: fallback`) — and `public/js/chat.js` handles static GitHub Pages / Vercel previews with zero downtime.

---

## 2. Grounded Knowledge + Translation Layer Architecture

1. **Input Translation & Normalization (`EmplowiseAssistant::translateInput`)**:
   - Detects Urdu script (`\p{Arabic}`) or Roman Urdu HR terms (*tankhwa*, *chutti*, *hazri*, *mulazim*, *qeemat*, *kharcha*, *qanoon*, *mashwara*, *naukri*, *rabta*, *kaun hai*, *kahan*).
   - Expands matched terms into canonical English intent tokens so intent scoring and follow-up chips stay accurate across languages.
2. **Grounded System Context (`EmplowiseAssistant::systemPrompt`)**:
   - Injects verified facts directly from `config/emplowise.php`:
     - **Published Retainers**: Starter (`PKR 40,000/mo`, non-negotiable, up to 20 staff, **3 recruitments included**), Business (`PKR 75,000/mo`, non-negotiable, up to 50 staff, **5–7 recruitments included**), Custom Retainer (**PKR 40,000 – 120,000/mo** interactive slider).
     - **Confirmed Services & Custom AI ERPs**: 14 plain-language HR services across 3 pillars (*Assess → Identify → Improve → Review*) plus affordable Custom AI ERPs (`/what-we-are-building`).
     - **Staff Perspectives**: Founder **Abdul Hadi** (#10, Strategic Marketer & Project Lead), Co-Founder **Muhammad Farooq** (#07, Managing Director & Drafting), Co-Founder **Umama Jamal** (#08, Managing Director & Research), and Coach & Advisor **Muhammad Ali** (#01, Brand Manager & Product Designer).
     - **Documented FAQs**: Top verified Q&As and explicit scope boundaries (`/free-hr-audit`).
   - Enforces reply language matching (English or Roman Urdu) and a 4-line / 45-word cap so answers remain concise and hallucination-free.

---

## 3. Setup Steps (Free Groq Key)

1. Sign in at [console.groq.com](https://console.groq.com) and create a free API key.
2. Set environment variables (in `.env` for Laravel / Docker, or Vercel / server environment settings):
   ```env
   GROQ_API_KEY=gsk_your_free_key_here
   GROQ_PRIMARY_MODEL=llama-3.3-70b-versatile
   GROQ_FALLBACK_MODEL=llama-3.1-8b-instant
   ```
3. Run `POST /api/chat` (or open the compact `Ask Emplowise` launcher in the bottom-right corner) to verify live Groq responses (`"source": "groq"`).
