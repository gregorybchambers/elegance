# Elegance

> Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins.

Code written by agents tends to arrive with extras: checks for states that cannot happen, layers that forward one call, options nobody asked for. Each looks harmless alone, but together they bury the problem the code solves, and a person still has to read it all.

This repository is a standard for keeping that from happening. It is a short set of principles, each with a question to ask of the work, such as "If I delete this, which requirement breaks?" The principles are written once and rendered twice: as skills that agents follow and as pages that people read. They cover work from requirements through design, code review and reporting to stakeholders, with versions for data engineering and Microsoft Fabric.

## What it renders

| Skill | Use it when |
|---|---|
| `elegance-requirements` | writing or checking a PRD (product requirements document) or feature spec |
| `elegance-architecture` | designing or checking a coding project before it is built |
| `elegance-review` | reviewing or finishing any code change |
| `elegance-review-data` | reviewing notebooks, SQL, dbt models and pipelines |
| `elegance-review-fabric` | reviewing Microsoft Fabric and Power BI work |
| `elegance-architecture-fabric` | designing or checking a Fabric estate: workspaces, layers, shortcuts, where the semantic model sits |
| `elegance-communicate` | writing or checking a README, quick start or user guide for a repository, or a short decision brief |
| `elegance-communicate-fabric` | writing or checking a stakeholder report-out notebook, or an end-user guide to a report or app |

For a coding project they run in order: `elegance-requirements` writes the PRD, `elegance-architecture` turns it into a design, and `elegance-review` checks the code. `elegance-communicate` then writes the documentation for its users. The PRD is the handoff, so each skill also works alone.

Each skill is a folder, `skills/<name>/`, with a matching human page in `pages/<name>.html`:

```
skills/elegance-review-fabric/
  SKILL.md                 always loaded when the skill runs: principles, questions, smells, guards, output
  references/examples.md   a before and after for each principle, read only when needed
  references/sources.md    official pages behind platform claims, read only when citing
```

SKILL.md stays lean because the examples and sources load only when the agent asks for them. It also works alone: if the `references/` files are missing, the skill carries on without them.

## Why smells?

A *smell* is a surface sign that something deeper may be wrong. Kent Beck coined the term, and Martin Fowler's *Refactoring* (1999) made it standard. A smell is a prompt to look closer, not a verdict: each one in a skill points to a principle, and that principle's question is the one to ask. You decide whether the change answers it.

Smells describe code, never the people who wrote it. Judgments about smell have long said as much about the one judging as about what's judged (Ally Louks, *Olfactory Ethics*, 2024), so a finding says what the code does and what to try, never that it's bad.

## Install

- **Claude Code or a repository:** copy the whole folder, for example `cp -R skills/elegance-review-fabric ~/.claude/skills/` (just you) or into a repo's `.claude/skills/` (everyone on that repo). Databricks Genie Code reads the same folder.
- **Your claude.ai account:** upload the folder as a zip, or a `.skill` package, where you manage skills. This carries the reference files too. Saving from a chat card stores `SKILL.md` alone, which works without the examples.

## How the source is organized

The standard varies along two axes, and each axis is a lens on the same principles rather than a new copy of them.

```
principles.toml        the core: principles, smells and guards
profiles/              domain: how the core reads for a kind of work
  data.toml              notebooks, SQL, pipelines (builds on the core)
  fabric.toml            Microsoft Fabric and Power BI (builds on data)
phases/                phase of work: how the skill is used
  requirements.toml      agree what to build and why, before design
  review.toml            check finished work (keeps everything its domain defines)
  architecture.toml      design where things live, before building
  communicate.toml       write documentation for users, and findings and decisions for stakeholders
templates/             the page and SKILL.md layouts
build.py               renders skills/ and pages/ from the above
evals/                 test cases for each skill
```

A profile or phase changes what it inherits in one way: a `[[lens]]` restates an inherited principle for its kind of work, and its own principles, smells and guards are added after the inherited ones.

**Only listed combinations are rendered.** A phase file asks for a pairing by having a table named for the domain: `[fabric]` in `phases/architecture.toml` renders `elegance-architecture-fabric`, and `[core]` renders `elegance-architecture`, for any coding project. Three phases by three domains could make nine skills; listing only the ones in use keeps the set small, and keeps skill descriptions distinct enough for an agent to pick the right one.

## Change something

1. Edit a source file (`principles.toml`, a profile or a phase). Never edit `skills/` or `pages/` by hand.
2. Run `python3 build.py` (Python 3.11 or later, no packages needed).
3. Commit the source and the rendered files together.

The build stops with an error if:

- any text uses British spelling (the list is in `principles.toml` under `[style]`),
- a lens names a principle the skill does not inherit,
- a smell points to a principle the skill does not have,
- a phase that starts afresh (it has a `keep` list) leaves an inherited principle neither restated nor dropped.

GitHub Actions runs the same build on every pull request and fails if the committed `skills/` or `pages/` differ from what the source renders.

A second check scans every skill with [SkillSpector](https://github.com/NVIDIA/SkillSpector), NVIDIA's open-source scanner for unsafe agent skills, and fails on any finding. It matches literal phrases, so it can flag harmless text: "without asking" reads to it as acting without permission. Reword the source when that happens. To run it yourself:

```bash
pip install skillspector==2.14.0   # needs Python 3.12 or later
skillspector scan skills --recursive --no-llm --fail-on-findings --fail-on-incomplete
```

## Add a pairing

To add, say, `elegance-architecture-data`: add a `[data]` table to `phases/architecture.toml` with a `skill_description` and a `[[data.lens]]` for any principle whose wording should change, then build. Add test cases under `evals/elegance-architecture-data/`.

Add a pairing when you find yourself needing it, not to fill the grid.

## Tests

Each folder in `evals/<skill>/` is one test case in the layout `claude plugin eval` reads: `prompt.md` (the request), `files/` (inputs), `graders/` (one checkable statement each) and `case.yaml` (what a good result looks like).

## Versions

The version in `principles.toml` matches the Git tag (`v0.1.1`). Consumers can pin a tag and copy the skill folders they need.

## License

Copyright 2026 Gregory B. Chambers.

- **Code** is under [Apache 2.0](LICENSE): `build.py`, `templates/`, `evals/` and `.github/`.
- **Text** is under [CC BY 4.0](LICENSE-CC-BY-4.0): everything else, including the principles, `profiles/`, `phases/`, `skills/` and `pages/`. If you share it or a version of it, credit Gregory B. Chambers, link to this repository and the license, and say what you changed.
