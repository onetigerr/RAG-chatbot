# Customer Support RAG Chatbot (Notion KB)

## Summary
A customer-support assistant built on RAG over a Notion knowledge base. Works 24/7 across messaging platforms (Telegram / WhatsApp / Slack) and via HTTP (FastAPI). Logs unknown queries to continuously improve KB coverage.

## Problem
- 15–20 hours/week spent answering repetitive questions.
- Slow responses → lost leads + lower customer satisfaction.
- Knowledge is fragmented and not systematically updated.

## Target Users
E-commerce, SaaS, and service businesses handling recurring inbound support requests.

## Value Proposition
- Reduce first-level ticket volume by ~40–60%.
- Instant 24/7 replies.
- Unknown questions captured → structured KB growth.

## Integrations (MVP)
- Knowledge Source: Notion pages/databases.
- Channels: Telegram / WhatsApp / Slack / HTTP (FastAPI).
- AI: OpenAI API (GPT-class) + RAG.
- Unknowns logging: file/table.

## Estimated Build Time
12–14 hours (MVP).

## I/O Specification

### Input (Unified format)
```json
{
  "user_id": "tg_918273645",
  "channel": "telegram",
  "text": "How do I return an item after 20 days?",
  "lang": "en"
}
```

### Output
```json
{
  "answer": "Yes, you can return your item within 30 days...",
  "confidence": 0.82,
  "citations": [{"title": "Returns & Exchanges", "url": "https://www.notion.so/.../abc123"}],
  "fallback": false
}
```

## Assumptions (MVP)
- Notion KB snapshot available (manual or API sync).
- One primary messaging channel in prod at first (Telegram).
- Responses grounded strictly in retrieved context.

## Success Metrics
- L1 Resolution Rate ≥40%.
- Time to First Response <5s.
- Unknowns ratio declines week-to-week.

## Definition of Done (MVP)
- End-to-end flow operational (Telegram + HTTP).
- Notion KB snapshot and citations work.
- Fallback + unknowns logging.
- Minimal tests for happy path + fallback.
