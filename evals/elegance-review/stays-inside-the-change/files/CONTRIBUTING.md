# Contributing

- One store class per table, in `stores/`. Only stores call `db.one` and `db.insert`; that is how the audit log hooks in.
- Scheduled jobs live in `jobs.py` and may run SQL directly.
