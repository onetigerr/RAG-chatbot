# Makefile Targets — Project Commands

| Target | Description |
|---------|-------------|
| `make dev` | Create virtualenv and install dependencies |
| `make notion-sync` | Pull KB pages from Notion API |
| `make chunk` | Generate text chunks from raw KB |
| `make embed` | Generate embeddings + build index |
| `make retrieve` | Retrieve Top‑K chunks for a sample query |
| `make answer` | Generate answer for query via RAG |
| `make run` | Launch FastAPI server |
| `make telegram` | Start Telegram bot (polling mode) |
| `make test` | Run unit and integration tests |
| `make clean` | Remove venv, cache, and temporary files |

---

## Notes
- All commands rely on `.env` variables.
- `make run` launches API at `http://localhost:8000/api/v1`.
