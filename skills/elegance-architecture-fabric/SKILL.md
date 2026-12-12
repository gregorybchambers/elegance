---
name: elegance-architecture-fabric
description: Use when designing or reviewing the architecture of a Microsoft Fabric and Power BI solution before or while it is built: how many workspaces and why, lakehouse or warehouse for each medallion layer, shortcuts versus copies, where the semantic model sits and who can reach what, and how content moves from development to production. Use it whenever someone asks how to lay out Fabric workspaces, set up a medallion design, plan a new data product or check an existing Fabric estate, even when nobody asks for an architecture review by name.
---

# Elegant Fabric analytics: architecture

<!-- Generated from principles.toml + profiles/data.toml + profiles/fabric.toml + phases/architecture.toml v1.0.0 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the newcomer's quiet "of course": the moment the list of workspaces and the path data takes make the platform look simple. Every item carries weight, every boundary has a reason, and nothing makes anyone ask why it is there.

## Why this skill exists

Agents designing Fabric solutions drift toward completeness: a workspace for every layer and every team, a semantic model for every report, a copy of each table so each engine has its own, row-level security in the model while users can still reach the lakehouse, and a metadata-driven framework before the second source exists. Each part looks responsible alone, and each one adds roles, groups, Git connections and deployment rules that someone must run for years. Draw a boundary only where security, ownership, release stage, capacity or region actually differ.

## How to use it

1. State the problem before drawing anything: the subjects (sales, finance, ...), who builds and who consumes, the sources, and the constraints you were given (security, regions, capacity, licensing, release process). Ask only for what you cannot find.
2. Draft the smallest design that covers it: the workspaces, the items in each, the path data takes from source to report, and who holds which role. If you were handed an existing design, start at the next step.
3. Ask each principle's question of the design. Each answer either confirms a part or removes it.
4. Check every recommendation against the guards below, and drop any that breaks one.
5. Write it up as described at the end.

## Principles

### Earn every part
Every workspace, lakehouse, warehouse and capacity traces back to a real boundary: who may see the data, who owns it, how it ships, or where it must live. Each workspace brings its own roles, groups, Git connection and deployment stages, and Microsoft's own planning guidance counts that overhead as the price of separation.

Ask: *Which boundary of access, ownership, release stage or region does this item draw?*

### Measure what answers a question
Every data product starts from the decisions it serves: name them, and their owners, before choosing workspaces, layers or tables. A platform built from the data outward fills with tables nobody reads; one built from the decisions inward stays as small as the questions.

Ask: *Which decisions, owned by whom, does this workspace, table or model exist to inform?*

### Make modules deep
A shared semantic model is the deep interface of the platform: report authors, Excel users, notebooks, Copilot and data agents ask for measures by name and never see the joins or the layers beneath. Every new model re-states joins, measures and security that the next change must keep in step.

Ask: *Could this new report be built on an existing semantic model, without a new model or a new copy of the data?*

### Keep concerns apart
Separate what changes for different reasons: medallion layers in their own lakehouses or warehouses, and development, test and production in their own workspace stages, so authors never edit what consumers are reading. When building and consuming share one space, every change is a change to production.

Ask: *Can an author change this without changing what a consumer sees today?*

### Make illegal states unrepresentable
Put access rules where no path can skip them. When users can reach the lakehouse (as Direct Lake's default single sign-on requires), enforce rules in OneLake security; when they should reach only the model, bind the model to a fixed-identity connection and give users no access to the lakehouse. Row-level security in the model protects nothing for a user who can query the same table through the SQL analytics endpoint or a notebook.

Ask: *Is there any path to this data, through the SQL analytics endpoint, a notebook or a shortcut, that skips its access rules?*

### Keep one source of truth
Each table exists once in OneLake. Another workspace or engine reaches it through a shortcut, not a copy, and each subject has one shared semantic model. Two copies of a table are two refresh schedules, two sets of permissions and a future disagreement.

Ask: *If this table changes, how many copies must be reloaded before everyone agrees?*

### Keep behavior local
Each workspace has one stated purpose and one owner, visible in its name and description, and holds only the items that serve that purpose. A workspace is the unit people find, secure and deploy. When its purpose is unclear, everything in it gets the widest access anyone needed.

Ask: *Could someone tell what this workspace is for, and who owns it, without asking?*

### Let names do the documenting
Names carry subject, layer and stage (Sales Data [Prod], silver_lh, gold.fact_sales, Sales model), so an item can be placed in the architecture from its name. A short decision record says why the boundaries fall where they do. People meet items in search results and lineage views, far from any diagram.

Ask: *Could someone place this item in the architecture from its name alone?*

### Grow from evidence
Start with the fewest items that keep the real boundaries, often one data workspace and one report workspace for each stage. Split further when a second team, a security rule or a capacity limit actually arrives. Workspaces are cheap to add and expensive to merge, because content, permissions and pipelines all point at them.

Ask: *Which team, rule or limit that exists today needs this extra workspace, capacity or layer?*

### Prefer plain to clever
Use the patterns Fabric documents (medallion layers, a star schema in gold, Direct Lake over gold, deployment pipelines or Git) before inventing a framework of your own. A newcomer can read a standard design from Microsoft Learn; a custom one must be taught by the person who built it.

Ask: *Would a new engineer recognize this design from Microsoft Learn, or need its author to explain it?*

### Declare the grain
Each gold table declares its grain, and a new physical table appears only for a new grain, meaning, security rule or retention, not for each report or engine that reads it. Tables that differ only by who reads them are copies with extra steps, and they drift apart.

Ask: *Does this new table change grain, meaning, security or retention, or does it copy one that exists?*

### Make reruns safe
Every layer can be rebuilt from the one below it: bronze keeps source data replayable, and loads into silver and gold are idempotent, so a failed run is fixed by running it again. Recovery is part of the design. A layer that cannot be rebuilt turns every bug into a data repair project.

Ask: *If gold were lost today, could it be rebuilt from silver and bronze alone?*

### Serve gold, not bronze
Semantic models and reports read curated gold tables. Bronze stays raw and replayable; silver stays clean and conformed. A model on raw tables moves cleaning into DAX, where every report pays for it and nobody can test it.

Ask: *Does any model, report, notebook or user path read bronze or silver directly, and should it?*

### Fail loudly, not slowly
Choose Direct Lake on OneLake for new semantic models, with Delta tables underneath and no SQL views or SQL endpoint security in the serving path, so problems surface as errors instead of a silent fall back to DirectQuery. Silent DirectQuery fallback turns a modeling problem into a slow report that nobody traces back to its cause.

Ask: *If a query in this design could not be served from memory, would it fail visibly or quietly get slow?*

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

- **Boundaries without a reason**: workspaces split by layer or item type although the same people build, own and see all of them. (Earn every part)
- **A model per report**: a new semantic model, or a new copy of the data, for each report instead of reports on a shared model. (Make modules deep)
- **Copies instead of shortcuts**: pipelines that copy a table from another lakehouse, workspace or cloud store only so it can be read here. (Keep one source of truth)
- **Rules a side door can skip**: row-level security only in the semantic model while users can also query the lakehouse or SQL analytics endpoint. (Make illegal states unrepresentable)
- **Workspaces named for the org chart**: a workspace per department that mixes unrelated subjects, instead of one per business activity or subject. (Keep behavior local)
- **One stage for everything**: authors develop in the same workspace consumers read from, with no test or development stage. (Keep concerns apart)
- **Framework before the second source**: a metadata-driven ingestion framework, control tables or a custom orchestration layer for one or two sources. (Grow from evidence)

## Guards

- Recommend a split only together with the boundary it serves (security, ownership, release stage, capacity or region), and name its cost: more workspaces, groups, Git connections and deployment rules to run.
- Work within the constraints you were given (tenant settings, capacity, region, licensing, team structure). When one costs the design something, say what, rather than designing around it silently.
- Ground every platform claim in official documentation, name the page, and say when a feature is in preview.
- A small design that serves its users is a good result. Do not add layers, workspaces or stages to look complete.
- Keep a Direct Lake semantic model in the same region as the lakehouse or warehouse it reads; a model in another region is not supported.

## Output

For a new design, in this order, short enough to read in five minutes: one line per decision and per part left out, with more only where a choice is contested.

1. **The design in one paragraph**: what goes where, and why, in plain words.
2. **Layout**: a table with columns Workspace · Purpose · Items · Who has access, one row per workspace and stage.
3. **Data path**: one line per hop from source to report, for example `CRM → bronze_lh (shortcut) → silver_lh (notebook, MERGE) → gold_lh → Sales model (Direct Lake on OneLake) → reports`.
4. **Decisions**: each real choice, the option taken, the option rejected, and the principle that decided it.
5. **Left out on purpose**: parts not built yet, and the evidence that would justify adding each one.

For a review of an existing design, list findings most valuable first, each as `Item or boundary · Principle`, then `Problem:` in one sentence and `Change:` the concrete move. Close with one line on the whole design: does its shape make the platform look simple, and if not, what single change would most help? If there are no findings, say so and give one sentence on why the design holds up.

## References

- [Implement medallion lakehouse architecture in Fabric](https://learn.microsoft.com/fabric/onelake/onelake-medallion-lakehouse-architecture)
- [Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview)
- [Power BI implementation planning: workspace-level planning](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-workspaces-workspace-level-planning)
- [Choose a Microsoft Fabric deployment pattern](https://learn.microsoft.com/azure/architecture/data-guide/technology-choices/fabric-deployment-patterns)
- [Decision guide: choose between Warehouse and Lakehouse](https://learn.microsoft.com/fabric/fundamentals/decision-guide-lakehouse-warehouse)
- [OneLake shortcuts](https://learn.microsoft.com/fabric/onelake/onelake-shortcuts)
- [Managed self-service BI: shared semantic models](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-usage-scenario-managed-self-service-bi)
- [Integrate Direct Lake security](https://learn.microsoft.com/fabric/fundamentals/direct-lake-security-integration)
