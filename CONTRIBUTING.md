# Contributing

The principles are written once and rendered twice: as skills that agents follow (`skills/`) and as pages that people read (`pages/`). This page covers changing the source, adding a skill and testing one. To use the skills, see the [README](README.md).

## How the source is organized

The standard varies along two axes, and each axis is a lens on the same principles rather than a new copy of them.

```
principles.toml        the core: principles, smells and guards
profiles/              domain: how the core reads for a kind of work
  data.toml              notebooks, SQL, pipelines (builds on the core)
  fabric.toml            Microsoft Fabric and Power BI (builds on data)
  powerbi.toml           Power BI report pages (builds on the core)
phases/                phase of work: how the skill is used
  requirements.toml      agree what to build and why, before design
  review.toml            check finished work (keeps everything its domain defines)
  architecture.toml      design where things live, before building
  design.toml            decide what a program shows and asks, on a page, in a terminal or in a Power BI report
  communicate.toml       write documentation for users, and findings and decisions for stakeholders
templates/             the page and SKILL.md layouts, and entry.md, the skill behind /elegance
build.py               renders skills/, pages/ and .claude-plugin/plugin.json from the above
.claude-plugin/        lets people install the skills as a plugin; marketplace.json is written by hand
evals/                 test cases for each skill
```

A profile or phase changes what it inherits in three ways. A `[[lens]]` restates one inherited principle for its kind of work. Its own principles, smells and guards are added after the inherited ones. Any other setting, such as `steps`, replaces the inherited one.

Each skill is a folder:

```
skills/elegance-review-fabric/
  SKILL.md                 always loaded when the skill runs: principles, questions, smells, guards, output
  references/examples.md   a before and after for each principle, read only when needed
  references/sources.md    official pages behind platform claims, read only when citing
```

SKILL.md stays lean because the examples and sources load only when the agent asks for them.

## Change something

1. Edit a source file (`principles.toml`, a profile or a phase). Never edit `skills/`, `pages/` or `.claude-plugin/plugin.json` by hand.
2. Run `python3 build.py` (Python 3.11 or later, no packages needed).
3. Commit the source and the rendered files together.

**You should see** one `rendered elegance-...` line for each skill. The build stops with an error, and writes nothing, if:

- the source, the templates, `README.md` or `CONTRIBUTING.md` use a British spelling listed in `principles.toml` under `[style]`,
- a lens names a principle the skill does not inherit,
- a smell points to a principle the skill does not have,
- a phase that starts afresh (it has a `keep` list) leaves an inherited principle neither restated nor dropped.

GitHub Actions runs the same build on every pull request and fails if the committed `skills/`, `pages/` or `plugin.json` differ from what the source renders.

## Scan the skills

A second check scans every skill with [SkillSpector](https://github.com/NVIDIA/SkillSpector), NVIDIA's open-source scanner for unsafe agent skills, and fails on any finding. It matches literal phrases, so it can flag harmless text: "without asking" reads to it as acting without permission. Reword the source when that happens. To run it yourself:

```bash
pip install skillspector==2.14.0   # needs Python 3.12 or later
skillspector scan skills --recursive --no-llm --fail-on-findings --fail-on-incomplete
```

## Add a pairing

A pairing is one phase for one domain, and only the ones a phase file lists are rendered. `[fabric]` in `phases/architecture.toml` renders `elegance-architecture-fabric`, and `[core]` renders `elegance-architecture`. The `elegance` skill, which picks one of the others, lists each by its `skill_description`, so a new skill appears there without further work. Listing only the ones in use keeps skill descriptions distinct enough for an agent to pick the right one, so add a pairing when you find yourself needing it, not to fill the grid.

To add, say, `elegance-architecture-data`:

1. Add a `[data]` table to `phases/architecture.toml` with its own `skill_description`.
2. Give the table every setting the phase leaves to its domains. In `architecture.toml` and `communicate.toml` those are `steps`, `output`, `definition`, `delight`, `drift`, `search` and `accent`. Without `steps` or `output` the build fails; the others fall back to wording written for code review.
3. Add a `[[data.lens]]` for each principle the build names after `lens or drop:`. These phases start afresh, so every inherited principle must be restated, or listed under `drop` at the top of the file to leave it out of every domain.
4. Run `python3 build.py`, then add test cases under `evals/elegance-architecture-data/`.

## Test a skill

Each folder in `evals/<skill>/` is one test case: [`prompt.md`](https://code.claude.com/docs/en/plugin-evals) (the request), `files/` (inputs), `graders/` (one checkable statement each) and `case.yaml` (what a good result looks like).

Tests run on your own Claude account and use up its allowance. Start with one case, run once:

```bash
claude plugin eval . --scaffold --allow-tools Write Edit --judge-model sonnet --case leaves-clean-code-alone --runs 1
```

**You should see** `Plugin under test: "elegance"` and a score with the skill and without it. `--scaffold` copies each case's input files into place; without it the agent has nothing to work on. Leave out `--case` and `--runs` to run everything, which is three runs of every case with the skill and three without.

One run says little, because the same case can score differently each time. Keep `--judge-model sonnet`: the smaller default grader has marked several correct answers wrong. Read the output before trusting a low score. When a skill reports findings on a case meant to be good, check them against the files first: if they are right, correct the case, not the skill.

Point each grader at the thing it judges:

- an answer in chat: `focus: last_message`
- a file the agent wrote: `focus: {source: file, path: README.md}`, with the file named in `prompt.md` so the agent saves it there

Avoid `focus: trace`, which shows the grader only the start and end of the session.

Cases that ask for `Bash` run without it here. To grant it, add `Bash` to `--allow-tools`; on Linux that also needs `bubblewrap` and `socat`.

## Versions

Version numbers follow [Semantic Versioning](https://semver.org). The version in `principles.toml` matches the Git tag, which adds a `v` in front. Raise it in the pull request that changes a skill, and tag the release after merging. `build.py` copies it into `plugin.json`, and installed copies update only when it changes. They update from `main`, so merging the pull request delivers the change.

While the version is below 1.0, choose the number by what changed for someone using the skills:

- **Raise the middle number** (0.1.1 to 0.2.0) for a new skill, new guidance in a skill, or a change that could break how someone uses one, such as a renamed skill.
- **Raise the last number** (0.2.0 to 0.2.1) for a fix that adds no guidance, such as a corrected fact or clearer wording.

Never change a release after it is published. Give any later change, however small, a new number.
