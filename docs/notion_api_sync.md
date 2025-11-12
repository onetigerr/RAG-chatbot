# Notion API Sync — MVP

## Goal
Fetch a live snapshot of the Notion Knowledge Base (KB) via the official Notion API and store it locally in `data/notion_raw/` (Markdown + JSON metadata), so the same downstream pipeline (chunk → embed → index) can be reused alongside manual export.

## Scope
1) **Credentials & Access**
   - Env vars:
     - `NOTION_API_KEY` — Internal Integration Secret.
     - `NOTION_ROOT_PAGE` — ID of the root page or database.
   - Share the relevant Notion pages/databases with the integration (Notion → Share → Invite integration).

2) **Resources to Query**
   - If root is a **page**: traverse child pages using `search` + filters.
   - If root is a **database**: use `databases/{id}/query` to fetch entries (articles/FAQ).

3) **Fields to Extract**
   - `title`, `url`, `last_edited_time`, `plain_text` (extracted from rich-text blocks).
   - Supported block types (MVP): `paragraph`, `heading_*`, `bulleted_list_item`, `numbered_list_item`, `callout`, `quote`.
   - Skip complex blocks (tables, inline databases) for MVP.

4) **Local Storage Layout**
   - For each page, write:
     - `data/notion_raw/<slug-or-id>.md` — plain Markdown (flattened text).
     - `data/notion_raw/<slug-or-id>.meta.json` — `{ page_id, title, url, last_edited_time, parents[] }`.

5) **Delta Updates**
   - Keep `data/notion_raw/_sync_state.json` with `last_sync_timestamp`.
   - On each run, pull only pages where `last_edited_time > last_sync_timestamp`.
   - Deletions are ignored in MVP (documented as a limitation).

6) **Pagination & Throttling**
   - Respect `has_more` / `next_cursor`.
   - Add 200–300 ms delay per page to avoid hitting rate limits.

7) **Encoding & Language**
   - Save UTF-8; do not force language.

8) **Security**
   - Read tokens only from env; never commit secrets.
   - Narrow Notion scope by sharing only the required pages with the integration.

## Make Targets (proposed)
- `make notion-sync` — run API sync to populate/update `data/notion_raw/*`.
- `make chunk` — build chunks → `data/chunks/*.jsonl`.
- `make embed` — build embeddings & vector index → `data/index/*`.

## Acceptance Criteria
- With `NOTION_API_KEY` and `NOTION_ROOT_PAGE` set, running `make notion-sync` creates at least one `*.md` and paired `*.meta.json` in `data/notion_raw/`.
- A subsequent run updates only pages changed since `last_sync_timestamp`.
- The downstream `make chunk && make embed` works without changes.
- Logs include counts for processed/updated/skipped pages and total duration.

## Limitations (MVP)
- Complex blocks (tables, inline databases) are skipped.
- Deletions in Notion are not reflected locally (no GC).
- No webhooks; run manually or via cron.

## Risks & Mitigations
- **Format mismatch:** write flattened Markdown/plain text; chunker should rely on text content, not layout.
- **API limits/changes:** add backoff on 429/5xx; keep the sync simple.
- **Sensitive data:** ensure the integration has access only to safe pages (no PII).

## Why This Fits in 1–3 Hours
- Read-only traversal of a limited set of block types.
- Simple serialization (one `.md` + one `.meta.json` per page).
- Reuse the existing downstream pipeline (no changes required).
