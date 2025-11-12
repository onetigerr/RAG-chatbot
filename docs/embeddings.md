# Embeddings & Index Plan — MVP

## Goal
Convert text chunks into vector embeddings and persist them as a lightweight local index for fast retrieval in the RAG pipeline.

---

## Inputs
- **Source folder:** `data/chunks/`
  - Files: `chunks-*.jsonl`
  - Each record has `text`, `page_id`, `chunk_id`, `title`, `url`, `order`, etc.

---

## Outputs
- **Target folder:** `data/index/`
- **File formats (MVP):**
  - `embeddings.parquet` — structured vector index (preferred)
  - or `embeddings.jsonl` — optional fallback (if Parquet not supported)
- Each row corresponds to one chunk with its vector embedding and metadata.

---

## Embedding Model
- **Default:** `text-embedding-3-small` (OpenAI) or equivalent.
- **Vector size:** 1536 dimensions (for the model above).
- **Input:** Cleaned `chunk.text` field.
- **Batching:** 50–100 chunks per request (respecting rate limits).
- **Token limit:** ~800 tokens per chunk (from chunking plan).

---

## Environment Variables
Defined in `.env`:

```
OPENAI_API_KEY=sk-...
EMBEDDING_MODEL=text-embedding-3-small
RETRIEVER_TOP_K=5
CONFIDENCE_THRESHOLD=0.45
```

---

## Index Schema (Parquet or JSONL)

| Field | Type | Description |
|-------|------|-------------|
| `chunk_id` | string | `<page_id>#<order>` unique identifier |
| `page_id` | string | Notion page ID |
| `title` | string | Page title |
| `url` | string | Original Notion URL |
| `order` | int | Sequential order within page |
| `text` | string | Cleaned text |
| `embedding` | array[float] | Dense vector (1536 floats) |
| `tokens` | int | Approx token count |
| `lang` | string? | Optional language code |
| `last_edited_time` | string | ISO timestamp |
| `parents` | array[string]? | Optional hierarchy |
| `model` | string | Embedding model name |

---

## File Layout Example

```
data/
 └─ index/
     ├─ embeddings-2025-11-12.parquet
     └─ embeddings-latest.parquet
```

---

## Retrieval Parameters (MVP)
- **Similarity metric:** Cosine similarity.
- **Top-K:** 5 (configurable via env or CLI).
- **Min-confidence threshold:** 0.45 (used later by fallback logic).
- **Distance function:** `1 - cosine_similarity(vec_a, vec_b)`.

---

## Make Targets
- `make embed` → generate embeddings + store index
  - Options (env or CLI flags):
    - `EMBEDDING_MODEL` — default: text-embedding-3-small
    - `EMBED_BATCH_SIZE` — default: 50
    - `INDEX_FORMAT` — parquet/jsonl

---

## Acceptance Criteria
- Running `make embed` with any non-empty `data/chunks/*.jsonl` produces an index file in `data/index/`.
- File contains ≥1 record with valid 1536-dim vector.
- Logs show processed chunk count, time, and model name.
- Schema matches the fields listed above.
- Re-running with the same inputs overwrites the existing index idempotently.

---

## Quality Gates
- No missing or empty `embedding` arrays.
- Vector length == model dimension.
- Embedding generation errors are logged with `chunk_id` and retried once.
- Non-ASCII text correctly encoded (UTF-8).

---

## Known Limitations
- Exact similarity search in-memory (no FAISS/ANN in MVP).
- No incremental update; full rebuild each run.
- No vector normalization persistence (computed on query).
- Dependent on external API rate limits (OpenAI).

---

## Future Enhancements
- Switch to FAISS / Chroma / LanceDB for scalable retrieval.
- Add incremental update (only new/changed chunks).
- Add model metadata/versioning for re-embedding detection.
- Implement caching for unchanged chunks (hash-based skip).
- Optional mixed precision or quantization for smaller footprint.

---

## Example (Pseudo CLI Flow)

```
make chunk
make embed
python -m rag.retrieve "How do I return an item?"
```

---

## Integration
- Downstream retriever reads from `data/index/embeddings-latest.parquet`
- Used directly by the `/answer` endpoint for Top-K retrieval.
