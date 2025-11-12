# Answer Generation — RAG Completion + Fallback

## Goal
Generate the final answer using retrieved context and LLM (OpenAI GPT).  
Ensure answers are grounded, polite, and consistent with KB context.  
Fallback safely when no confident information is found.

---

## Inputs
- Retrieved Top‑K chunks (with `score`, `text`, `url`, `title`).
- Original user question.
- Confidence score (from retriever).

---

## Outputs
- JSON `{answer, confidence, citations, fallback}`.

---

## Prompt Template (MVP)
```
You are a helpful customer support assistant.
Answer the question strictly based on the provided context.
If the context does not contain enough information, say you don't know.

Question:
{{question}}

Context:
{{top_k_chunks_joined}}

Rules:
- Use the same language as the question.
- Be concise (max 3 sentences).
- Never fabricate information.
- Include short citations if available.
- If unsure, respond with polite fallback.
```
---

## Fallback Logic
- Triggered if `confidence < CONFIDENCE_THRESHOLD` or retrieved context is empty.
- Respond with:
  `"I couldn't find this information in our knowledge base, but I'll forward your request."`
- Log query to `unknowns`.

---

## Citations Handling
- Extract URLs and titles from retrieved chunks.
- Include up to 3 citations in answer tail, e.g.  
  “See: *Returns & Exchanges*, *Refund Policy*.”

---

## Make Target
`make answer` — debug generation pipeline locally.

---

## Acceptance Criteria
- Input question with KB context → coherent grounded answer.
- Missing KB context → polite fallback.
- Output JSON fields match schema in README.
- Same answer across repeated runs with same context.

---

## Future Enhancements
- Multi-turn context memory.
- Citation re‑ranking.
- Style customization (formal/informal tone).
