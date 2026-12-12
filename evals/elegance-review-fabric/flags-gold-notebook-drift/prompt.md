---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

This Fabric notebook loads our gold fact table nightly; the Direct Lake model reads it. Anything to clean up before it goes into the pipeline?

Input files: load_fact_sales.py
