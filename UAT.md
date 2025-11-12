# User Acceptance Tests — MVP

## Scenario 1 — KB answer found
**User question:**  
`How can I return a product within 30 days?`

**Expected answer:**
- “You can return your product within 30 days if you have the receipt.”
- `fallback = false`
- At least one citation link.

**Example Output:**
```json
{
  "answer": "You can return your product within 30 days if you have the receipt.",
  "confidence": 0.80,
  "citations": [
    {
      "title": "Returns & Exchanges",
      "url": "https://www.notion.so/.../abc123"
    }
  ],
  "fallback": false
}
```

---

## Scenario 2 — KB answer found
**User question:**  
`Do you ship internationally?`

**Expected answer:**
- “Yes, we ship internationally…”
- `fallback = false`
- At least one citation.

**Example Output:**
```json
{
  "answer": "Yes, we ship internationally. Delivery takes 7–12 business days.",
  "confidence": 0.75,
  "citations": [
    {
      "title": "Shipping Policy",
      "url": "https://www.notion.so/.../ship123"
    }
  ],
  "fallback": false
}
```

---

## Scenario 3 — KB answer NOT found → fallback
**User question:**  
`Can I exchange a product after 6 months?`

**Expected answer:**
- Polite decline
- No hallucinations
- Logged to `unknowns`
- `fallback = true`

**Example Output:**
```json
{
  "answer": "I couldn't find information about this in our knowledge base. I will forward your request.",
  "confidence": 0.20,
  "citations": [],
  "fallback": true
}
```
