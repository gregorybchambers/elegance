---
name: "elegance"
description: "Use when the user names elegance on its own ('/elegance', 'use elegance here', 'make this elegant') without saying which elegance skill. Finds the one that fits the work at hand and follows it."
---

# Elegance

<!-- Generated from templates/entry.md and each skill's description, v0.10.0, by build.py. Edit the source, not this file. -->

Find the elegance skill that fits the work at hand, then do the work with it. This skill only chooses. The principles and the output format are in the one you choose.

## Skills

- `elegance-architecture`: Use when designing or checking the architecture of a coding project before it is built: turning a PRD or requirements into modules, interfaces, data ownership and boundaries.
- `elegance-architecture-fabric`: Use when designing or checking a Microsoft Fabric estate: workspaces, medallion lakehouses or warehouses, shortcuts, where the semantic model sits, access paths and dev-to-prod stages.
- `elegance-communicate`: Use when writing or checking documentation for people who use a GitHub repository, tool or app (README, quick start, user guide), or a short decision brief about a coding project.
- `elegance-communicate-fabric`: Use when writing or checking a Fabric stakeholder report-out or pre-build decision brief, or an end-user guide to a Fabric or Power BI report or app: purpose, dependencies, quick start, step-by-steps.
- `elegance-design`: Use when writing or checking anything a person looks at or answers while it runs: an app or phone page, a home dashboard, or a script or command-line tool that prints progress and messages or asks questions.
- `elegance-design-powerbi`: Use when planning, designing, building or checking what a Power BI report or dashboard shows its readers, from executive overviews to daily operational pages: the headline, visuals, titles, slicers and layout of a new report, a redesign, or a page that is cluttered or goes blank.
- `elegance-requirements`: Use when writing or checking a PRD, product requirements, a feature spec or scope for a coding project, or turning a request, thread or meeting notes into requirements before design.
- `elegance-review`: Use when asked to review, check or finish code, a diff or a pull request, including a plain 'review this before I merge'. Checks it against the elegant programming principles and reports what to delete, merge, rename or simplify.
- `elegance-review-data`: Use when reviewing or finishing data engineering work (notebooks, SQL, dbt models, pipelines, metric views on Databricks, Snowflake or Fabric) against the elegant data principles.
- `elegance-review-fabric`: Use when reviewing or finishing Microsoft Fabric and Power BI work (medallion notebooks, pipelines, Direct Lake semantic models, DAX, TMDL/PBIP, reports) against the elegant Fabric principles.

## Choose

1. **Find the work.** Use the first of these that settles it: what the user asked for along with this skill, what this conversation is working on, the uncommitted changes, this branch's changes against its base, the files in the folder.
2. **Match the stage the work has reached.** An idea or a list of wants, a design not yet built, a screen or prompt people use, changed code, and a page for readers each have their own skill. Go by what the work is, not by file type: a design written in Markdown is a design.
3. **Match the platform.** Where a `-fabric`, `-data` or `-powerbi` skill fits, use it in place of the general one. Fabric work takes `-fabric` even when it is a notebook or SQL. What a Power BI page shows its readers takes `-powerbi`; its model, measures and files in a code review take `-fabric`.
4. **When more than one still fits,** use the one for what the user is about to do next, and offer the other in one closing line. Use two only when the user asked for both, or when the change itself holds both kinds of work, such as application code and a dbt model. Then give each part to its own skill and write one report.
5. **When none fits,** say so and carry on without one. When there is no work to find, or two choices would lead to different work and nothing settles it, ask one question that names the likely choices.

## Do the work

1. Load the chosen skill by name with your skill tool. If you have no such tool, read `../<skill name>/SKILL.md`. If it is not installed, tell the user which one to install.
2. Say which skill you chose and why in one line, so a wrong choice is easy to correct.
3. Follow that skill from start to finish. When the user gave no instruction, check what is there and report; leave the files as they are. When they asked for something to be written or built, do that, then check your own result against the skill before handing it over.
