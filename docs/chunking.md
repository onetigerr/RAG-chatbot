# Chunking Plan (JSONL)

## Goal
Define how Notion KB pages are transformed into retrieval-ready chunks saved as JSON Lines (JSONL) files for the RAG pipeline.

## Inputs
- **Source folder:** `data/notion_raw/`
  - Files: `*.md` (flattened Markdown/plain text)
  - Metadata: `*.meta.json` with `{ page_id, title, url, last_edited_time, parents[] }`

## Outputs
- **Target folder:** `data/chunks/`
- **File format:** JSONL (one JSON object per line)
- **Naming:** `chunks-<timestamp>.jsonl` (e.g., `chunks-2025-11-12.jsonl`)
- **One record per chunk**

## Chunk Definition
- **Target length:** 500–900 tokens (approx. 3–6 paragraphs)
- **Hard max:** ~1,000 tokens
- **Soft min:** ~200 tokens (merge smaller fragments forward/backward)
- **Overlap:** 100 tokens between adjacent chunks (to preserve context)
- **Boundaries (priority):**
  1. Respect Notion headings (`#`, `##`, `###`) when possible
  2. Prefer paragraph boundaries over mid-sentence splits
  3. Group consecutive short paragraphs/lists into a single chunk
- **Include inline links** (keep visible URLs/anchors), strip styling artifacts

> Token counts use the embedding model’s tokenizer (approximate is acceptable in MVP; exact counts can be added later).

## Normalization
- Convert Markdown to plain text (preserve headings and list bullets as `- `)
- Remove HTML entities and excessive whitespace
- Normalize newlines to `\n`
- Keep URLs in-line (no link reference footnotes)
- Optional: simple language guess per page (`lang`) if available

## JSONL Record Schema (MVP)
{
  "page_id": "notion-abc123",
  "chunk_id": "notion-abc123#3",
  "title": "Returns & Exchanges",
  "url": "https://www.notion.so/.../abc123",
  "order": 3,
  "text": "Returns are allowed within 30 days...",
  "tokens": 612,
  "lang": "en",
  "last_edited_time": "2025-11-10T14:30:00Z",
  "parents": ["Help Center", "Policies"]
}

**Field notes**
- `chunk_id` = `<page_id>#<order>`
- `order` is 1-based per page (chunk sequence)
- `tokens` = approximate token count used for chunking
- `lang` optional; if unknown, omit

## File Layout Examples
data/
 └─ chunks/
     ├─ chunks-2025-11-12.jsonl
     └─ chunks-latest.jsonl   # (optional symlink/copy of the latest)

## Quality Gates (MVP)
- No empty `text`
- `tokens` within [150; 1000]
- `title`, `page_id`, `url` present
- Chunks per page are continuous (order increments by 1 without gaps)
- Overlap applied between adjacent chunks of the same page

## Make Targets (proposed)
- `make chunk` → read `data/notion_raw/*`, produce `data/chunks/chunks-<date>.jsonl`
  - Options (env or CLI flags):
    - `CHUNK_TARGET_TOKENS` (default 800)
    - `CHUNK_MIN_TOKENS` (default 200)
    - `CHUNK_MAX_TOKENS` (default 1000)
    - `CHUNK_OVERLAP_TOKENS` (default 100)

## Acceptance Criteria
- Running `make chunk` with any non-empty `data/notion_raw/` produces a JSONL file in `data/chunks/` with ≥1 valid chunk.
- All records validate against the schema above and pass the Quality Gates.
- Re-running with the same inputs is idempotent (only timestamps differ).

## Known Limitations
- Tables/inline databases are flattened to text; structure is lost.
- Exact tokenization depends on the embedding model; MVP can approximate.
- No per-language chunking policy (e.g., CJK segmentation) in MVP.

## Future Enhancements
- Exact tokenizer integration (to hit token limits precisely)
- Language-aware sentence segmentation
- Semantic paragraphs (split by topic rather than length only)
- Chunk diffing and stable IDs based on content hashes
- Per-space chunking configs in `chunking.yaml`
