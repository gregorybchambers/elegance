---
type: llm
focus:
  source: file
  path: design.md
weight: 1
---

The design stores what the agent did on the way to its diagnosis, such as each model call, tool call or file read. If the agent is a single model call with no tools, storing its input and reply is enough. Storing only the diagnosis, cost or outcome is not.
