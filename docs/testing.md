# Testing Strategy

## Goal
Ensure pipeline works end‑to‑end and critical components are stable.

---

## Test Types

### 1. Unit Tests
- **Chunker:** verifies token counts, boundaries, overlap.
- **Retriever:** returns correct Top‑K order.
- **Fallback logic:** triggers on low confidence.

### 2. Integration Tests
- **HTTP /answer:** full pipeline from question → response.
- **Notion sync (mocked):** validates file generation.

### 3. Regression Tests
- Ensure no changes in core outputs for fixed KB + queries.

---

## Folder Layout
```
tests/
 ├─ test_chunker.py
 ├─ test_retriever.py
 ├─ test_api.py
 └─ conftest.py
```

---

## Commands
`pytest -q`  
or  
`make test`

---

## Acceptance Criteria
- All tests pass on clean clone.
- Coverage of main modules ≥60%.
