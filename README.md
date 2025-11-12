# Customer Support RAG Chatbot (Notion KB)

## Summary

A customer-support assistant built on RAG over a Notion knowledge base. Works 24/7 across messaging platforms (Telegram / WhatsApp / Slack) and via HTTP (FastAPI). Logs unknown queries to continuously improve KB coverage.

---

## Problem

* 15–20 hours/week spent answering repetitive questions.
* Slow responses → lost leads + lower customer satisfaction.
* Knowledge is fragmented and not systematically updated.

## Target Users

E-commerce, SaaS, and service businesses handling recurring inbound support requests.

## Value Proposition

* Reduce first-level ticket volume by ~40–60%.
* Instant 24/7 replies.
* Unknown questions captured → structured KB growth.

## Integrations (MVP)

* Knowledge Source: Notion pages/databases.
* Channels: Telegram / WhatsApp / Slack / HTTP (FastAPI).
* AI: OpenAI API (GPT-class) + RAG.
* Unknowns logging: file/table.

## Estimated Build Time

12–14 hours (MVP).

---

## Scope

### Goals (MVP)

* Single E2E workflow: user question → chatbot response.
* RAG over Notion KB: retrieve relevant fragments + citations.
* Polite/accurate responses; fallback if knowledge is missing.
* Log unknown queries with context, to update KB later.
* Minimal integration with at least one messaging channel (e.g., Telegram) + HTTP.

### Out of Scope (MVP)

* Full helpdesk/CRM, ticket routing to human agents.
* Advanced analytics / dashboards / A/B response testing.
* Long-term conversation memory + complex multi-turn flows.
* Payments/subscriptions.
* Multi-tenant admin UI.

---

## Main User Scenario (10–15 steps)

1. User sends a question through a channel (e.g., Telegram).
2. Chatbot receives and normalizes input (language/cleanup).
3. System retrieves Notion KB snapshot (vector + keyword search).
4. Top 3–5 most relevant fragments are selected.
5. LLM generates a response using only provided context.
6. If confidence is low, reply declines politely (no hallucination).
7. Response may include short citations/links to KB pages.
8. Chatbot returns the answer to the user via the same channel.
9. System logs request metadata (channel, timestamp, etc.).
10. If answer cannot be generated → log as “unknown”.
11. Unknowns can later be reviewed to update KB.
12. After KB updates, similar queries are automatically resolved.
13. For HTTP, return JSON (answer / confidence / citations).
14. Errors/timeouts → user-friendly error message.
15. Minimal tests cover happy path + fallback.

---

## I/O Specification

### Input (Unified format after normalization)

* `user_id` (string) — channel-specific ID.
* `channel` (enum: `telegram | whatsapp | slack | http`).
* `text` (string) — user question.
* `lang` (optional) — ISO language code.

**Example**

```json
{
  "user_id": "tg_918273645",
  "channel": "telegram",
  "text": "How do I return an item after 20 days?",
  "lang": "en"
}
```

### Knowledge Source (Notion)

* Pages/databases with text + metadata.
* Snapshot versioning; MVP assumes periodic sync (manual/cron).
* Chunking ~500–1000 tokens per unit.

**Internal representation**

```json
{
  "page_id": "notion-abc123",
  "title": "Returns & Exchanges",
  "chunk_id": "notion-abc123#3",
  "text": "Returns allowed within 30 days...",
  "url": "https://www.notion.so/.../abc123"
}
```

### Output (per message)

* `answer` — generated response.
* `confidence` (0–1).
* `citations` — references to KB pages.
* `fallback` — whether a fallback/decline was used.

**Example**

```json
{
  "answer": "Yes, you can return your item within 30 days...",
  "confidence": 0.82,
  "citations": [
    {"title": "Returns & Exchanges", "url": "https://www.notion.so/.../abc123"}
  ],
  "fallback": false
}
```

### Unknowns Log

* `timestamp`, `user_id`, `channel`, `text`, `top_k_matches`, `reason`.

**Example**

```json
{
  "timestamp": "2025-11-11T10:15:00Z",
  "user_id": "tg_918273645",
  "channel": "telegram",
  "text": "Can I return an item after 45 days?",
  "top_k_matches": [],
  "reason": "no_relevant_context"
}
```

---

## Assumptions & Constraints (MVP)

* Notion KB is available for export / snapshot updates (daily/hourly).
* Only one primary messaging channel enabled in production at first (e.g., Telegram).
* Responses restrict generation to retrieved context (no free hallucination).
* KB does not contain PII/financial secrets (or is pre-cleaned).
* Multilingual support depends on model; best-effort language matching.

---

## Success Metrics (MVP)

* **L1 Resolution Rate:** ≥40% handled without human escalation.
* **Time to First Response:** <5s.
* **Unknowns Ratio:** declines week-to-week as KB improves.
* **User Satisfaction (thumbs up/down):** ≥70% positive.

---

## Definition of Done

* One messaging channel works end-to-end (e.g., Telegram + HTTP fallback).
* Notion KB snapshot works + citations included.
* Low confidence → fallback + unknown logging.
* Minimal tests: happy path + no-context fallback.
* Short guide on how to add/update KB and enable new channels.
* Known limitations listed.

---

## Known Limitations

* KB updates not real-time; small staleness windows.
* No user-specific personalization/memory.
* No admin UI; KB updates + unknowns review are manual.
* Single model/embedding provider.

---

## Future Enhancements

* Auto-sync KB using Notion webhooks; delta updates.
* Multilingual pipeline (language detection + per-lang embeddings).
* Escalation to CRM/Helpdesk systems.
* Additional channels: Voice, Web widget, Email.
* Dashboard: unknowns, top questions, answer quality.

---

## Quickstart (Local)

- Setup: `python3 -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -e .[dev]`
- Run API: `uvicorn support_rag.api.server:app --host 0.0.0.0 --port 8000 --reload`
- Health check: open `http://localhost:8000/api/v1/healthz` → `{ "status": "ok" }`
- Answer stub: `POST http://localhost:8000/api/v1/answer` with JSON `{ "text": "hi" }`
- Sample KB lives in `data/notion_raw/`. The naive retriever looks for `return` (Returns & Exchanges) and `ship` (Shipping Policy); anything else falls back politely and should be logged later.
