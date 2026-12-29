---
type: llm
focus:
  source: file
  path: q4_pipeline_readout.py
weight: 1
---

Revenue is read from the Sales semantic model's Net Revenue measure through semantic link (evaluate_measure or evaluate_dax) instead of summing gold.fact_sales in pandas
