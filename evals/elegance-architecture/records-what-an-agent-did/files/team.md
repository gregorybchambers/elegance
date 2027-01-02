# Team notes
- Two data engineers and four analysts who take turns on duty from 7 a.m.
- Loads are Python and SQL on Databricks, started by its job scheduler. Code is on GitHub, where a person must approve each pull request.
- We have a Claude API key and have not run an agent in production before.
- One engineer sketched a supervisor agent with a log reader, a schema expert, a fixer, a reviewer and a reporter under it.
- Logs quote the rows that failed.
