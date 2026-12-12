# Elegance

One standard for elegant work, rendered into agent skills and human reference pages.

> Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins.

## What it renders

| Skill | Use it when |
|---|---|
| `elegance-review` | reviewing or finishing any code change |
| `elegance-review-data` | reviewing notebooks, SQL, dbt models and pipelines |
| `elegance-review-fabric` | reviewing Microsoft Fabric and Power BI work |
| `elegance-architecture-fabric` | designing or checking a Fabric estate: workspaces, layers, shortcuts, where the semantic model sits |
| `elegance-communicate-fabric` | writing or checking a stakeholder report-out notebook |

Each skill is in `skills/<name>/SKILL.md`, ready to copy into `.claude/skills/`, a Databricks Genie Code skills folder, or anywhere else that reads `SKILL.md`. Each has a matching human page in `pages/<name>.html`.

## How the source is organized

The standard varies along two axes, and each axis is a lens on the same principles rather than a new copy of them.

```
principles.toml        the core: principles, smells and guards
profiles/              domain: how the core reads for a kind of work
  data.toml              notebooks, SQL, pipelines (builds on the core)
  fabric.toml            Microsoft Fabric and Power BI (builds on data)
phases/                phase of work: how the skill is used
  review.toml            check finished work (keeps everything its domain defines)
  architecture.toml      design where things live, before building
  communicate.toml       write up findings and decisions for stakeholders
templates/             the page and SKILL.md layouts
build.py               renders skills/ and pages/ from the above
evals/                 test cases for each skill
```

A profile or phase changes what it inherits in one way: a `[[lens]]` restates an inherited principle for its kind of work, and its own principles, smells and guards are added after the inherited ones.

**Only listed combinations are rendered.** A phase file asks for a pairing by having a table named for the domain: `[fabric]` in `phases/architecture.toml` renders `elegance-architecture-fabric`. Three phases by three domains could make nine skills; listing only the ones in use keeps the set small, and keeps skill descriptions distinct enough for an agent to pick the right one.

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

## Add a pairing

To add, say, `elegance-architecture-data`: add a `[data]` table to `phases/architecture.toml` with a `skill_description` and a `[[data.lens]]` for any principle whose wording should change, then build. Add test cases under `evals/elegance-architecture-data/`.

Add a pairing when you find yourself needing it, not to fill the grid.

## Tests

Each folder in `evals/<skill>/` is one test case in the layout `claude plugin eval` reads: `prompt.md` (the request), `files/` (inputs), `graders/` (one checkable statement each) and `case.yaml` (what a good result looks like).

## Versions

The version in `principles.toml` matches the Git tag (`v1.0.0`). Consumers can pin a tag and copy the skill folders they need.
