# Telegram Adapter — MVP

## Goal
Allow users to interact with chatbot through Telegram messages.

---

## Implementation
- **Library:** `python-telegram-bot` or `aiogram` (any async version).
- **Mode:** polling (simpler for MVP).  
- **Polling interval:** 1–2s.

---

## Workflow
1. User sends a message.
2. Bot normalizes input (remove emojis, trim spaces).
3. Sends HTTP POST to `/answer` endpoint.
4. Receives JSON `{answer, fallback, confidence}`.
5. Replies with `answer` text in same chat.
6. On fallback → add 🤔 emoji or “I’ll forward this to support.”

---

## Env Variables
```
TELEGRAM_BOT_TOKEN=123456:ABCDEF
API_BASE_URL=http://localhost:8000/api/v1
```
---

## Acceptance Criteria
- Sending “How do I return a product?” → instant KB-based reply.
- Fallback text shown for unknowns.
- Errors handled gracefully (network timeout, invalid JSON).
