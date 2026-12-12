---
name: elegance-review-fabric
description: Use when reviewing or finishing Microsoft Fabric and Power BI work: lakehouse or warehouse notebooks, pipelines, materialized lake views, Direct Lake semantic models, DAX measures, TMDL or PBIP files, or reports in a bronze, silver and gold medallion design. Checks the change against the elegant Fabric principles and reports what to delete, move to the right layer, define once or make safe to rerun. Use it after any Fabric or Power BI change meant for others, even when nobody asked for a review by name.
---

# Elegant Fabric analytics: review

<!-- Generated from principles.toml + profiles/data.toml + profiles/fabric.toml + phases/review.toml v1.0.0 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the reader's quiet "of course": the moment the shape of the code makes the problem look simple. Every part carries weight, nothing surprises, and nothing makes the reader ask why it is there.

## Why this skill exists

Agents working in Fabric and Power BI drift in their own ways: calculated columns in the model instead of columns in gold, FILTER over a whole table inside CALCULATE, IFERROR and BLANK-to-zero patches, bi-directional relationships to make a visual work, a whole-table overwrite of gold, a Direct Lake model pointed at bronze or at SQL views, and helper code pasted into every notebook. On top of the data danger that numbers can look right while being wrong, Fabric adds a quieter one: a model can silently fall back to DirectQuery and just get slow. Read each change as the person who must defend both the totals and the report's speed.

## How to use it

1. Get the change: the diff against the base branch, or the files you were pointed at. Judge the changed lines, reading only as much surrounding code as you need to judge them. Do not audit untouched code.
2. Read the change once to understand what it is for. Then ask each principle's question of it.
3. Check every candidate finding against the guards below, and drop any that breaks one.
4. Prefer findings that delete, merge or inline. A suggested change that adds code must make the result clearer, and should say how.
5. Report as described at the end.

## Principles

### Earn every part
Every table and column in the semantic model is used by a measure, a relationship or a visual. Derived columns are computed in gold, not as calculated columns in the model. Accidental complexity is paid for by every future reader and every future change, long after the author has forgotten why it was added.

Ask: *Does anything in the model read this column, and could gold compute it instead?*

### Measure what answers a question
Start from the decision: name the decision, its owner, and the question each table, measure or page answers before building it. Analytics exists to change a decision. Data gathered first and questioned later yields tables nobody trusts and dashboards nobody opens.

Ask: *Which decision, owned by whom, does this table, measure or page inform?*

### Make modules deep
Shared transforms live in one deep place: a custom library installed in a Fabric Environment, or a user data function when pipelines, notebooks, warehouse T-SQL or Power BI must all call it. Not pasted into each notebook or chained with %run. The interface is the part everyone pays for. Depth is what they get in return.

Ask: *Is this helper defined once, in an Environment library or a user data function, or copied into this notebook?*

### Keep concerns apart
Each medallion layer has one job: bronze keeps data as it arrived, silver cleans and conforms it, gold shapes it for business use, the semantic model holds measures and security, and reports present. Intertwined concerns cannot be changed, tested or reused one at a time.

Ask: *Is this logic in the layer whose job it is?*

### Make illegal states unrepresentable
Declare quality rules where data lands, for example as constraints on materialized lake views that fail the refresh, instead of IFERROR and BLANK-to-zero patches in DAX. Warehouse keys are NOT ENFORCED, so they never prove a grain on their own. A check repeated in ten places is a rule stated ten times, and one of them will drift.

Ask: *Could a constraint where the data lands remove this patch from the measure?*

### Keep one source of truth
Each measure is defined once in the semantic model, and other measures build on it. Reports, Copilot and data agents reuse it; nobody re-sums a column. Two copies of a fact are a future disagreement.

Ask: *Does this measure reuse the base measure, or restate its logic?*

### Keep behavior local
A notebook declares its inputs in a parameters cell that pipelines override, and reads environment values (lakehouse names, connections) from a Variable Library instead of %run chains or hard-coded workspace names. Every hop to another file costs attention, and attention is what reviews run out of first.

Ask: *Can I see every input this notebook depends on in its first cells?*

### Let names do the documenting
Column names carry meaning, unit and type (amount_usd, order_date, is_refunded). Comments record the business rule and where it came from. A comment that restates the code doubles the reading and will go stale first.

Ask: *Could someone use this column correctly from its name alone?*

### Grow from evidence
Write plain SQL or a plain notebook for the table you have. Build the metadata-driven framework when the third pipeline proves the pattern. Speculative options are guesses about the future, and each one is a branch every reader must hold in mind.

Ask: *How many real pipelines use this abstraction today?*

### Prefer plain to clever
DAX that states its intent: Boolean filters (with KEEPFILTERS where needed) instead of FILTER over a table, DIVIDE instead of IFERROR, SELECTEDVALUE instead of IF(HASONEVALUE(...)), and VAR for repeated expressions. Code is read far more often than it is written, frequently by someone tired or new.

Ask: *Would a report author read this measure as the rule it implements?*

### Declare the grain
Every table and query states what one row represents, and a uniqueness test proves it. Most wrong totals are fan-out: a join that quietly turns one row per order into one row per order line.

Ask: *What does one row of this result mean, and what test proves it?*

### Make reruns safe
Reruns stay idempotent through MERGE or an overwrite scoped to one date or partition. A whole-table overwrite of a gold table replaces every file, so Direct Lake cannot frame it incrementally and must reload from cold. Pipelines get rerun after failures, backfills and fixes. A rerun that duplicates rows or shifts dates is a silent bug.

Ask: *What happens to this table, and to the Direct Lake model on top of it, if this runs twice?*

### Serve gold, not bronze
Semantic models and reports read curated gold tables. Bronze stays raw and replayable; silver stays clean and conformed. A model on raw tables moves cleaning into DAX, where every report pays for it and nobody can test it.

Ask: *Which layer does this read from, and is serving it that layer's job?*

### Fail loudly, not slowly
Build Direct Lake models so problems surface as errors: Direct Lake on OneLake, or DirectLakeBehavior set to DirectLakeOnly, with Delta tables underneath rather than SQL views, and security in the model rather than at the SQL endpoint. Silent DirectQuery fallback turns a modeling problem into a slow report that nobody traces back to its cause.

Ask: *If this model fell back to DirectQuery, would anyone find out?*

## Layers

### Bronze
Data exactly as it arrived, in a lakehouse.

- Do not clean or reshape here, so any later layer can be rebuilt from it.
- Use a OneLake shortcut instead of a copy when the source already sits in OneLake, ADLS, S3 or Google Cloud Storage.
- No semantic model or report reads bronze. Access is the tightest of any layer.

### Silver
Cleaned, deduplicated and conformed Delta tables, each at a declared grain.

- Standardize types and formats once, here, rather than in each consumer.
- Declare quality rules as materialized lake view constraints or tests, so bad rows stop the load before gold.
- Load late or changed rows with MERGE.

### Gold
Business-ready star schema: facts at a consistent grain and dimensions for filtering, in a lakehouse or warehouse.

- Compute derived columns here, not as calculated columns in the model.
- Turn on V-Order (or the readHeavyForPBI profile) for Spark-written tables that Direct Lake reads.
- Load with MERGE or a scoped overwrite so Direct Lake can frame incrementally.
- Create a new physical table only for a change of grain, meaning, security or retention, not for each engine that reads it.

### Semantic model
A Direct Lake model over gold: relationships, measures and security.

- Explicit measures, with key and raw fact columns hidden.
- Single-direction relationships; CROSSFILTER inside a measure when one calculation needs both directions.
- One shared date table, with Auto date/time turned off.
- Saved as PBIP with TMDL so each table and measure diffs cleanly in Git.

### Report
Visuals that present measures.

- Business logic lives in measures, not in per-visual filters or visual-level calculations that repeat a rule.
- Saved in PBIR format so a review shows what changed.

## Smells to look for

- **Defensive checks for impossible states**: null checks, try/except or fallbacks for data a type or earlier check already guarantees. (Make illegal states unrepresentable)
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
- **Calculated columns over Direct Lake**: columns or tables added with DAX in a Direct Lake model that gold could compute. (Earn every part)
- **Helpers pasted across notebooks**: the same function defined in several notebooks or pulled in through %run, instead of an Environment library or a user data function. (Make modules deep)
- **%pip install in a scheduled notebook**: inline installs in production notebooks, so each run may resolve different versions; use an Environment published in Full mode. (Make reruns safe)
- **FILTER over a table in CALCULATE**: CALCULATE(..., FILTER(Table, Table[Col] = value)) where a Boolean filter would do. (Prefer plain to clever)
- **IFERROR and BLANK-to-zero patches**: IFERROR, ISERROR or IF(ISBLANK(...), 0, ...) hiding bad data or division by zero. (Make illegal states unrepresentable)
- **Copied measure logic**: SUM(Sales[Amount]) or the same filter restated across measures instead of building on a base measure. (Keep one source of truth)
- **Bi-directional relationships on the model**: relationships set to filter both ways to make one visual work. (Keep behavior local)
- **Auto date/time left on**: a hidden date table for every date column instead of one shared date table. (Keep one source of truth)
- **Views or endpoint security under Direct Lake**: model tables bound to SQL views, or row-level security on the SQL analytics endpoint. (Fail loudly, not slowly)
- **Whole-table overwrite of gold**: mode("overwrite") on a large gold table that Direct Lake reads. (Make reruns safe)
- **Model on bronze**: a semantic model or report reading raw bronze tables. (Serve gold, not bronze)
- **.pbix in Git**: binary report or model files committed instead of PBIP with TMDL and PBIR. (Prefer plain to clever)

## Guards

- Never suggest a change that makes the code harder to read, even if it is shorter.
- Respect the codebase's existing conventions. A locally elegant change that breaks the house pattern costs more than it saves.
- Keep compatibility code that real users depend on. Remove it only where nothing outside the change calls it.
- Keep checks at true boundaries: user input, network, files and other systems' data.
- Zero findings is a good result. Do not invent findings to seem thorough.
- Changing a join, filter or deduplication changes the numbers. Say so in the finding, and suggest comparing row counts and key totals before and after.
- Hold production-bound work (scheduled jobs, certified metrics, anything a dashboard or Genie space reads) to the full standard. Review scratch exploration only for whether its numbers are right.
- Point to the single source the team already uses. Do not propose a new semantic layer or tool to hold one metric.
- Say when a change will cause DirectQuery fallback or a cold Direct Lake reload, as well as when it changes the numbers.
- When you can reach the model, run the Best Practice Analyzer (semantic link's run_model_bpa) and treat its findings as evidence. Keep only those that pass the other guards.
- Recommend a Fabric feature (Environment library, user data function, materialized lake view, Variable Library, shortcut) only when it removes duplication or makes the change easier to read. Name the feature and the Microsoft Learn page.

## Output

List findings most valuable first, each in this shape:

```
path/to/file.py:42 · Principle name
Problem: one sentence.
Change: the concrete edit, with a short snippet when it helps.
```

Then one closing line on the whole change: does its shape make the problem look simple, and if not, what single change would most help? If there are no findings, say so and give one sentence on why the change holds up.

## References

- [Implement medallion lakehouse architecture in Fabric](https://learn.microsoft.com/fabric/onelake/onelake-medallion-lakehouse-architecture)
- [Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview)
- [How Direct Lake works: DirectQuery fallback](https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works)
- [Materialized lake views: data quality](https://learn.microsoft.com/fabric/data-engineering/materialized-lake-views/data-quality)
- [Warehouse table constraints](https://learn.microsoft.com/fabric/data-warehouse/table-constraints)
- [Table maintenance and optimization](https://learn.microsoft.com/fabric/fundamentals/table-maintenance-optimization)
- [Fabric user data functions](https://learn.microsoft.com/fabric/data-engineering/user-data-functions/user-data-functions-overview)
- [Manage Apache Spark libraries in Fabric](https://learn.microsoft.com/fabric/data-engineering/library-management)
- [NotebookUtils for Variable Library](https://learn.microsoft.com/fabric/data-engineering/notebookutils/notebookutils-variable-library)
- [Star schema guidance for Power BI](https://learn.microsoft.com/power-bi/guidance/star-schema)
- [DAX: avoid FILTER as a filter argument](https://learn.microsoft.com/dax/best-practices/dax-avoid-avoid-filter-as-filter-argument)
- [DAX: DIVIDE function vs divide operator](https://learn.microsoft.com/dax/best-practices/dax-divide-function-operator)
- [Power BI Desktop projects (PBIP)](https://learn.microsoft.com/power-bi/developer/projects/projects-overview)
