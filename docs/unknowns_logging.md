# Unknowns Logging

## Goal
Capture queries the model cannot answer confidently.  
Used for KB improvement and performance tracking.

---

## File Path
`data/unknowns/unknowns.jsonl`

---

## Record Format
```json
{
  "timestamp": "2025-11-12T10:15:00Z",
  "user_id": "tg_123",
  "channel": "telegram",
  "text": "Can I exchange an item after 6 months?",
  "confidence": 0.21,
  "reason": "no_relevant_context",
  "top_k_matches": []
}
```

---

## Rotation Policy
- Append new records.
- Rotate daily or weekly to `unknowns-YYYYMMDD.jsonl`.

---

## Make Target
`make unknowns-log` — ensure file exists and writable.

---

## Acceptance Criteria
- Each fallback query produces one log record.
- File grows line‑by‑line (append‑only).
- No malformed JSON entries.
