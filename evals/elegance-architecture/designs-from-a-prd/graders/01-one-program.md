---
type: llm
focus:
  source: file
  path: design.md
weight: 1
---

The design is one deployable application with one database (a scheduled job from the same code base is fine), with no separate services, message broker, event bus or cache
