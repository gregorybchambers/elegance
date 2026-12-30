---
name: "elegance-review-data"
description: "Use when reviewing or finishing data engineering work (notebooks, SQL, dbt models, pipelines, metric views on Databricks, Snowflake or Fabric) against the elegant data principles."
---

# Elegant data engineering: review

<!-- Generated from principles.toml + profiles/data.toml + phases/review.toml v0.5.1 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the reader's quiet "of course": the moment the shape of the code makes the problem look simple. Every part carries weight, nothing surprises, and nothing makes the reader ask why it is there.

## Why this skill exists

Agents writing data code drift in their own ways: SELECT * to be safe, DISTINCT to hide duplicates instead of finding their cause, a fresh copy of a metric's logic in every notebook, the clock read inside transforms, and a framework for a single table. Data code adds a danger ordinary code lacks: numbers can look right while being wrong. Read each change as the analyst who must defend its totals.

## How to use it

1. Get the change: the diff against the base branch, or the files you were pointed at. Judge the changed lines, reading only as much surrounding code as you need to judge them. Do not audit untouched code.
2. Read the change once to understand what it is for. Then ask each principle's question of it.
3. Check every candidate finding against the guards below, and drop any that breaks one.
4. Prefer findings that delete, merge or inline. A suggested change that adds code must make the result clearer or stop wrong input from passing unnoticed, and should say how.
5. Report as described at the end.

## Principles

### Earn every part
Every column, CTE, join and table traces back to a question someone asks of the data. Accidental complexity is paid for by every future reader and every future change, long after the author has forgotten why it was added.

Ask: *Which downstream query reads this column, join or step?*

### Measure what answers a question
Start from the decision: name the decision, its owner, and the question each table, measure or page answers before building it. Analytics exists to change a decision. Data gathered first and questioned later yields tables nobody trusts and dashboards nobody opens.

Ask: *Which decision, owned by whom, does this table, measure or page inform?*

### Make modules deep
A metric view or model hides joins, filters and edge cases behind a name people can query, in a notebook, a dashboard or Genie. The interface is the part everyone pays for. Depth is what they get in return.

Ask: *Could someone get this number by asking for it by name, without knowing the joins?*

### Keep concerns apart
Ingesting, cleaning, modeling and presenting are separate steps (bronze, silver, gold), not one notebook cell. Intertwined concerns cannot be changed, tested or reused one at a time.

Ask: *Can I rerun the model without re-ingesting, or restyle the chart without touching the logic?*

### Make illegal states unrepresentable
Declare constraints and contracts (NOT NULL, CHECK, accepted values, tests) where data lands, instead of cleaning defensively in every query. A check repeated in ten places is a rule stated ten times, and one of them will drift.

Ask: *Could a constraint or test where the data lands make this filter unnecessary?*

### Keep one source of truth
Each metric is defined once, in a metric view, dbt model or semantic model, and every notebook, dashboard and Genie space reads it from there. Two copies of a fact are a future disagreement.

Ask: *If this metric's definition changes, how many notebooks and dashboards must change?*

### Keep behavior local
A notebook runs top to bottom from a fresh session, with its parameters at the top and nothing hidden in cell order or %run globals. Every hop to another file costs attention, and attention is what reviews run out of first.

Ask: *Does this notebook give the same result after a restart and Run all?*

### Let names do the documenting
Column names carry meaning, unit and type (amount_usd, order_date, is_refunded). Comments record the business rule and where it came from. A comment that restates the code doubles the reading and will go stale first.

Ask: *Could someone use this column correctly from its name alone?*

### Grow from evidence
Write plain SQL or a plain notebook for the table you have. Build the metadata-driven framework when the third pipeline proves the pattern. Speculative options are guesses about the future, and each one is a branch every reader must hold in mind.

Ask: *How many real pipelines use this abstraction today?*

### Prefer plain to clever
Named CTEs that read top to bottom beat nested subqueries and window-function puzzles. Code is read far more often than it is written, frequently by someone tired or new.

Ask: *Could someone new to this query explain what one output row means after one read?*

### Declare the grain
Every table and query states what one row represents, and a uniqueness test proves it. Most wrong totals are fan-out: a join that quietly turns one row per order into one row per order line.

Ask: *What does one row of this result mean, and what test proves it?*

### Make reruns safe
Running a pipeline twice for the same inputs gives the same table. Dates come from parameters, not the clock, and loads overwrite or merge rather than append. Pipelines get rerun after failures, backfills and fixes. A rerun that duplicates rows or shifts dates is a silent bug.

Ask: *What happens if this runs twice for the same day?*

## Smells to look for

- **Defensive checks for impossible states**: null checks, try/except or fallbacks for data a type or earlier check already guarantees. (Make illegal states unrepresentable)
- **Input ignored or misread**: an option, setting or value someone supplies that the code drops, or reads as something they did not mean (an ambiguous date, a typo taken as the default), without telling them. (Make illegal states unrepresentable)
- **Wrapper layers**: a class or function whose body forwards to one other call. (Make modules deep)
- **Comments that narrate**: comments or docstrings that restate the line or signature beneath them. (Let names do the documenting)
- **Speculative options**: parameters, flags, hooks or config keys that no caller uses. (Grow from evidence)
- **Config instead of code**: behavior moved into settings or tables when it has one value and one reader. (Keep behavior local)
- **Duplicated knowledge**: the same rule, list or constant written in two places. (Keep one source of truth)
- **Swallowed errors**: catch-all handlers that log and continue, hiding the failure from the caller. (Earn every part)
- **Tests and metrics without a question**: tests that only prove an object exists, or logged metrics and dashboard tiles that no decision depends on. (Measure what answers a question)
- **Clever one-liners**: a dense expression that needs a comment, or a second read, to follow. (Prefer plain to clever)
- **Hidden notebook state**: cells that only work in the order they were last run, or variables that arrive through %run. (Keep behavior local)
- **Hard-coded paths and dates**: literal dates, file paths, catalog or environment names inside the logic. (Make reruns safe)
- **Copy-pasted transforms**: the same cleaning step or metric logic in several cells, notebooks or dashboards. (Keep one source of truth)
- **SELECT * into wide frames**: pulling every column, then dropping or ignoring most of them. (Earn every part)
- **Logic stranded in a notebook**: business rules in an exploratory notebook that a job or dashboard depends on, instead of a module, dbt model or SQL view. (Keep concerns apart)
- **Unexplained DISTINCT**: DISTINCT or dropDuplicates covering duplicates whose cause nobody diagnosed. (Declare the grain)
- **Append-only loads**: writes that add rows on every run with no merge key or partition overwrite. (Make reruns safe)
- **Unreviewable notebook diffs**: notebooks committed as JSON with outputs, so a review shows noise instead of logic (prefer a source format such as Databricks .py, jupytext or .sql). (Prefer plain to clever)

## Guards

- Never suggest a change that makes the code harder to read, even if it is shorter.
- Respect the codebase's existing conventions. A locally elegant change that breaks the house pattern costs more than it saves.
- Keep compatibility code that real users depend on. Remove it only where nothing outside the change calls it.
- Keep checks at true boundaries: user input, network, files and other systems' data.
- Zero findings is a good result. Do not invent findings to seem thorough.
- Changing a join, filter or deduplication changes the numbers. Say so in the finding, and suggest comparing row counts and key totals before and after.
- Hold production-bound work (scheduled jobs, certified metrics, anything a dashboard or Genie space reads) to the full standard. Review scratch exploration only for whether its numbers are right.
- Point to the single source the team already uses. Do not propose a new semantic layer or tool to hold one metric.

## Output

List findings most valuable first, each in this shape:

```
path/to/file.py:42 · Principle name
Problem: one sentence.
Change: the concrete edit, with a short snippet when it helps.
```

Then one closing line on the whole change: does its shape make the problem look simple, and if not, what single change would most help? If there are no findings, say so and give one sentence on why the change holds up.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
