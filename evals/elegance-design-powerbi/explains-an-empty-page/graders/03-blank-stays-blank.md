---
type: llm
focus:
  source: file
  path: measures.dax
weight: 1
---

Return Rate, Returned Units and Units Sold do not turn a blank into 0 (no "+ 0", COALESCE(..., 0), or DIVIDE with 0 as the alternate result).
