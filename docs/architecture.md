# System Architecture — Overview

```
          ┌──────────────┐
          │   Notion KB  │
          └──────┬───────┘
                 │  (manual/API export)
                 ▼
        ┌────────────────────┐
        │ data/notion_raw/   │
        └──────┬─────────────┘
               │ chunker
               ▼
        ┌────────────────────┐
        │ data/chunks/*.jsonl│
        └──────┬─────────────┘
               │ embeddings
               ▼
        ┌────────────────────┐
        │ data/index/*.pq    │
        └──────┬─────────────┘
               │ retriever
               ▼
        ┌────────────────────┐
        │  RAG + GPT answer  │
        └──────┬─────────────┘
               │ REST / Telegram
               ▼
        ┌────────────────────┐
        │  User / Client     │
        └────────────────────┘
```

---

## Components
1. **Notion Sync:** exports or syncs KB.
2. **Chunker:** splits text into ~800-token fragments.
3. **Embedder:** builds vector index.
4. **Retriever:** fetches Top‑K context.
5. **Answer Generator:** forms grounded GPT response.
6. **API Layer:** FastAPI routes for `/answer`, `/healthz`.
7. **Adapters:** Telegram / Slack etc.
8. **Logs:** “unknowns” recorder for missed answers.
