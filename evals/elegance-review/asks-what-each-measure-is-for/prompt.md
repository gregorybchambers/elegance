---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I've added tests and metrics to the checkout module so we're better covered. Can you review them? alerts.yml is everything we alert on, and it's the only place we use metrics.

Input files: checkout.py, test_checkout.py, alerts.yml
