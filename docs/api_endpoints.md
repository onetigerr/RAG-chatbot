# FastAPI Endpoints — MVP

## Base URL
`/api/v1`

---

## Endpoints

### `POST /answer`
- **Description:** Main entry point — generate answer via RAG.
- **Input:**
```json
{
  "user_id": "tg_123",
  "channel": "telegram",
  "text": "How can I return a product?",
  "lang": "en"
}
```
- **Output:**
```json
{
  "answer": "You can return your product within 30 days...",
  "confidence": 0.82,
  "citations": [{"title": "Returns & Exchanges", "url": "https://..."}],
  "fallback": false
}
```
- **Status Codes:**
  - 200 — success
  - 400 — bad input
  - 500 — internal error

---

### `GET /healthz`
- Returns `{ "status": "ok" }` if service is live.

### `GET /metrics`
- Returns simple counters (requests, fallbacks, errors).

### `GET /unknowns`
- Returns last 100 unknowns (for admin/debug).

---

## Acceptance Criteria
- `/answer` responds < 3s for known KB query.
- `/healthz` always available.
- `/unknowns` shows recent logged entries.
