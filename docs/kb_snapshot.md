# Notion KB Snapshot — MVP

## Goal
Provide a reproducible way to extract a local snapshot of the Notion knowledge base (KB) for RAG.

MVP requires:
1) A local copy of relevant Notion pages
2) Stable folder structure
3) Manual update procedure

---

## Source of Truth
Primary KB lives in Notion.
Pages are exported manually.

---

## Export Method (MVP)
1) In Notion → Export
2) Format: Markdown
3) Include subpages: Yes
4) Download archive
5) Extract into:
   data/notion_raw/

No API required in MVP.

---

## Folder Structure

data/
 └─ notion_raw/      # raw export
 └─ chunks/          # cleaned + chunked (JSONL)
 └─ index/           # embeddings + vector index

Example:
data/notion_raw/
 ├─ returns.md
 ├─ shipping.md
 └─ faq.md

---

## Update Procedure (Manual)
1) Export pages from Notion as Markdown
2) Extract into `data/notion_raw/`
3) Run:
   - `make chunk`  → generate chunks → `data/chunks/*.jsonl`
   - `make embed`  → generate embeddings → `data/index/...`

---

## Notes
- Manual export is sufficient for MVP.
- Later iteration may switch to Notion API + delta updates.
- KB should not contain sensitive PII.

---

## Future (optional)
- Automatic sync via Notion API
- Webhook-based delta updates
- Versioning (snapshot timestamp)
