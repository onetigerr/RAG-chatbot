# Retriever & Similarity Search — MVP

## Goal
Implement lightweight in-memory retrieval over the local embeddings index to power the RAG pipeline.  
The retriever finds Top‑K most relevant chunks for a given query and provides confidence signals for fallback logic.

---

## Inputs
- **Embeddings index:** `data/index/embeddings-*.parquet`
- **User query:** string (`text` from API/CLI input)

---

## Outputs
A ranked list of retrieved chunks with similarity scores and a computed overall confidence.

**Example (Python dict):**
```json
{
  "query": "How can I return a product?",
  "top_k": [
    {
      "chunk_id": "notion-abc123#2",
      "page_id": "notion-abc123",
      "title": "Returns & Exchanges",
      "url": "https://www.notion.so/.../abc123",
      "score": 0.83,
      "text": "Returns allowed within 30 days..."
    },
    {
      "chunk_id": "notion-xyz789#1",
      "page_id": "notion-xyz789",
      "title": "Refund Policy",
      "url": "https://www.notion.so/.../xyz789",
      "score": 0.74,
      "text": "Refunds are processed within 5 business days..."
    }
  ],
  "confidence": 0.83
}
```

---

## Algorithm
1. Compute embedding vector for query text using same model as index (`EMBEDDING_MODEL`).  
2. Load all embeddings from `embeddings.parquet` into memory (MVP).  
3. Normalize vectors (L2 norm) for cosine similarity.  
4. Compute cosine similarity between query vector and each chunk vector.  
5. Sort by score (descending) and take Top‑K (default 5).  
6. Calculate overall `confidence` = max(score).  
7. Return Top‑K with metadata (`title`, `url`, etc.).

---

## Similarity Metric
Cosine similarity:

```
cosine(a, b) = (a · b) / (||a|| * ||b||)
distance = 1 - cosine(a, b)
```

All vectors normalized before multiplication.

---

## Confidence & Fallback
- `confidence = max(top_k.score)`  
- If `confidence < CONFIDENCE_THRESHOLD` → system returns **fallback** response.  
- Default threshold = **0.45** (adjustable via `.env`).

Confidence categories:
| Range | Meaning | Action |
|-------|----------|---------|
| ≥0.70 | High | Use retrieved chunks confidently |
| 0.45–0.70 | Medium | Still use, but indicate uncertainty |
| <0.45 | Low | Trigger fallback + log to `unknowns` |

---

## Environment Variables (from `.env`)
```
RETRIEVER_TOP_K=5
CONFIDENCE_THRESHOLD=0.45
EMBEDDING_MODEL=text-embedding-3-small
INDEX_PATH=data/index/embeddings-latest.parquet
```

---

## Make Targets (proposed)
- `make retrieve QUERY="your question"` → print Top‑K chunks with scores.

---

## Acceptance Criteria
- Given a valid index, retriever returns Top‑K relevant chunks sorted by similarity.
- Confidence correctly equals top‑1 score.
- Below-threshold queries trigger fallback path.
- Retrieval results include URLs and titles.
- Mean retrieval time < 2 seconds for ≤5k chunks.

---

## Quality Gates
- No NaN/Inf scores after normalization.
- All returned chunks have `score` in [0,1].
- Same embedding model used for query and index.

---

## Known Limitations
- Full in-memory search (no ANN); not optimized for large datasets.
- No semantic re-ranking (pure cosine metric).  
- No multilingual normalization (query vs. doc language).

---

## Future Enhancements
- Replace in-memory search with FAISS/Chroma/LanceDB (ANN).  
- Add hybrid retrieval (vector + keyword BM25).  
- Add cross-encoder re-ranking for higher precision.  
- Confidence calibration via validation set.  
- Cache recent query embeddings.

---

## Example (CLI Simulation)
```
$ make retrieve QUERY="Can I return a product?"
Top‑5 chunks:
1. [0.83] Returns & Exchanges — Returns allowed within 30 days...
2. [0.74] Refund Policy — Refunds are processed within 5 days...
3. [0.60] Delivery Issues — In case of damaged items...
4. [0.40] Shipping Info — International shipping options...
5. [0.32] Warranty — Limited 1‑year coverage...
Confidence: 0.83 (accepted)
```
