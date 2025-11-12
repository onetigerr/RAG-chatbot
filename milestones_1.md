# Milestone Plan (v1) — Customer Support RAG Chatbot (Notion KB)

This plan references detailed Markdown specs for each component. All documentation is included in this repository.

---

## Milestone v0.1 — MVP (12–14h)
**Goal:** End‑to‑end prototype from Notion KB to Telegram answers.

### Documentation
- Project overview: [README.md](../README.md)
- Acceptance tests: [UAT.md](../UAT.md)
- KB snapshot (manual export): [docs/kb_snapshot.md](docs/kb_snapshot.md)
- Notion API sync (optional MVP+): [docs/notion_api_sync.md](docs/notion_api_sync.md)
- Chunking plan: [docs/chunking.md](docs/chunking.md)
- Embeddings & index: [docs/embeddings.md](docs/embeddings.md)
- Retriever (similarity & confidence): [docs/retriever.md](docs/retriever.md)
- Answer generation & fallback: [docs/answer_generation.md](docs/answer_generation.md)
- FastAPI endpoints: [docs/api_endpoints.md](docs/api_endpoints.md)
- Telegram adapter: [docs/telegram_adapter.md](docs/telegram_adapter.md)
- Unknowns logging: [docs/unknowns_logging.md](docs/unknowns_logging.md)
- Makefile targets: [docs/make_targets.md](docs/make_targets.md)
- Architecture overview: [docs/architecture.md](docs/architecture.md)
- Testing strategy: [docs/testing.md](docs/testing.md)

### Deliverables
- Local E2E chatbot (Notion → Chunk → Embed → Retrieve → Answer).
- `/answer` endpoint + Telegram integration.
- Fallback + unknowns logging.
- Minimal tests green; `/healthz` OK.

---

## Milestone v0.2 — API & Multilingual Upgrade
**Goal:** Improve automation and language coverage.

### Documentation
- Roadmap: [docs/roadmap.md](docs/roadmap.md)
- Notion API sync (cron/webhook): [docs/notion_api_sync.md](docs/notion_api_sync.md)
- Retriever (hybrid search outline): [docs/retriever.md](docs/retriever.md)
- Answer generation (multilingual notes): [docs/answer_generation.md](docs/answer_generation.md)

### Deliverables
- Automated Notion sync via API.
- Language detection + EN/ES handling.
- Hybrid retrieval prototype (vector + keyword).
- Basic metrics/logging surfaced.

---

## Milestone v0.3 — Scalability & Smart Context
**Goal:** Scale retrieval; boost precision.

### Documentation
- Embeddings backends (FAISS/Chroma): [docs/embeddings.md](docs/embeddings.md)
- Retriever (ANN + re‑ranking): [docs/retriever.md](docs/retriever.md)
- Architecture (updated diagram): [docs/architecture.md](docs/architecture.md)

### Deliverables
- Vector DB backend (FAISS/Chroma).
- Cross‑encoder re‑ranking.
- Multi‑turn memory prototype.
- CI/CD automation.

---

## Milestone v1.0 — Production Release
**Goal:** Production‑ready, multi‑channel, observable.

### Documentation
- Roadmap (final adjustments): [docs/roadmap.md](docs/roadmap.md)
- API endpoints (stable contract): [docs/api_endpoints.md](docs/api_endpoints.md)
- Telegram/Slack/WhatsApp adapters: [docs/telegram_adapter.md](docs/telegram_adapter.md)
- Unknowns logging (ops & analytics): [docs/unknowns_logging.md](docs/unknowns_logging.md)

### Deliverables
- Real‑time Notion sync (webhooks).
- Admin dashboard (unknowns, metrics).
- Slack + WhatsApp + Web widget.
- Monitoring/rate‑limit/metrics.
- Docker images + deployment pipeline.
