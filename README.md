# Elegance

> Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins.

Elegance is a set of skills that teach coding agents, such as Claude Code, to write and review work this way. Each skill has a matching page for people. It is for anyone who approves or maintains what an agent wrote.

## Why it matters

Code written by agents tends to arrive with extras: checks for states that cannot happen, layers that forward one call, options nobody asked for. Each looks harmless alone. Together they bury the problem the code solves, and someone still has to decide whether to accept it.

The idea is older than agents. "Elegance is not a dispensable luxury," Edsger Dijkstra wrote in 1996, "but a factor that often decides between success and failure" ([EWD1237](https://www.cs.utexas.edu/~EWD/transcriptions/EWD12xx/EWD1237.html)). He meant elegant as "ingeniously simple and effective". Research since then shows what its absence costs:

- **Reading is most of the job.** 78 professional developers, observed for 3,148 working hours, spent about 58% of their time understanding code ([Xia et al., 2018](https://ink.library.smu.edu.sg/sis_research/3779)).
- **Poor code is slower to change.** Across 39 commercial codebases, low-quality code had 15 times more defects, and resolving an issue in it took 124% longer on average ([Tornhill and Borg, 2022](https://arxiv.org/abs/2203.04374)). This shows a link, not a cause, and quality was scored by a tool from one author's company.
- **Reviewers may not notice.** In 617 pull requests to one project, agents' code was nearly 1.9 times as redundant as people's. In a wider sample, reviewers were more often neutral or positive about the agents' work than about people's ([Huang et al., 2026](https://arxiv.org/abs/2601.21276v1)).

None of these studies tested this standard. They show why a decision to accept code deserves a reason.

## How it enables better decisions

Each principle asks one question, so a decision rests on a reason you can check, not on taste:

| You are deciding | Ask |
|---|---|
| whether a requirement belongs in the first version | Which fact we have today makes it necessary? |
| whether to split a system into more parts | Which requirement breaks without this split? |
| whether to accept a change | If I delete this, which requirement breaks? |
| whether to keep a metric or dashboard | Which decision, owned by whom, does it inform? |

## Quick start

You need [Claude Code](https://code.claude.com/docs) and Git. A skill is a folder of instructions, with no programs in it. This example reviews a sample file and changes nothing.

1. Get the code:
   ```bash
   git clone https://github.com/gregorybchambers/elegance
   cd elegance
   ```
2. Install one skill for yourself:
   ```bash
   mkdir -p ~/.claude/skills
   cp -R skills/elegance-review ~/.claude/skills/
   ```
3. Start Claude Code in this folder with `claude`, then ask for a review:
   ```
   /elegance-review evals/elegance-review/flags-agent-drift/files/invoices.py
   ```

**You should see** a list of findings. Wording varies. One of five from a real run:

```
invoices.py:63 · Earn every part
Problem: The catch-all turns any failure into a total of 0, so a database outage
looks the same as "nothing is owed".
Change: Delete the try/except and let the error reach the caller.
```

That review ended by replacing the 39-line function with this:

```python
def total_unpaid(invoices: Iterable[Invoice]) -> int:
    return sum(inv.amount_cents for inv in invoices if not inv.paid)
```

Now type `/elegance-review` in your own project to check your latest changes.

## Pick a skill

| Skill | Use it when |
|---|---|
| [`elegance-requirements`](https://gregorybchambers.github.io/elegance/pages/elegance-requirements.html) | writing or checking a PRD (product requirements document) or feature spec |
| [`elegance-architecture`](https://gregorybchambers.github.io/elegance/pages/elegance-architecture.html) | designing or checking a coding project before it is built |
| [`elegance-review`](https://gregorybchambers.github.io/elegance/pages/elegance-review.html) | reviewing or finishing any code change |
| [`elegance-review-data`](https://gregorybchambers.github.io/elegance/pages/elegance-review-data.html) | reviewing notebooks, SQL, dbt models and pipelines |
| [`elegance-review-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-review-fabric.html) | reviewing Microsoft Fabric and Power BI work |
| [`elegance-architecture-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-architecture-fabric.html) | designing or checking a Fabric estate: workspaces, layers, shortcuts, where the semantic model sits |
| [`elegance-communicate`](https://gregorybchambers.github.io/elegance/pages/elegance-communicate.html) | writing or checking a README, user guide or on-screen messages for a repository, or a short decision brief |
| [`elegance-communicate-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-communicate-fabric.html) | writing or checking a stakeholder report-out notebook, or an end-user guide to a report or app |

On a coding project, use them in order: requirements, architecture, review, communicate. Each also works alone. Each link opens the skill's page for people, with its principles and examples.

## Install it elsewhere

Copy the whole skill folder.

- **For everyone on a repository:** copy it into that repository's `.claude/skills/`.
- **Your claude.ai account:** upload the folder as a zip where you manage skills.
- **Databricks Genie Code:** choose **Customizations**, **Skills**, **New**, then **Upload from computer** ([Databricks skills guide](https://learn.microsoft.com/en-us/azure/databricks/genie-code/skills)).

To update, copy the folder again, or copy from a [release](https://github.com/gregorybchambers/elegance/releases).

## What to know before you act on a finding

**Shorter is not the goal.** The version that reads more easily wins, even when it is longer.

**A finding is advice.** The agent sees the code, not every reason behind it. If you can answer the principle's question, keep the code.

**A smell is a place to look, not a verdict.** Each skill also lists *smells*: surface signs of a deeper problem, such as an error handler that hides every failure. Kent Beck coined the term while helping Martin Fowler with *Refactoring* (1999), and Fowler notes that [smells don't always indicate a problem](https://www.martinfowler.com/bliki/CodeSmell.html). Each one points to a principle, whose question settles it.

**Smells describe code, never the people who wrote it.** Ally Louks's thesis [*Olfactory Ethics*](https://www.repository.cam.ac.uk/handle/1810/375695) (2024) describes how smell is used to signal a person's worth in a way that "short-circuits conscious reflection". A finding should invite reflection: it says what the code does and what to try, never that it's bad.

## Get help or contribute

Ask a question or report a problem in [Issues](https://github.com/gregorybchambers/elegance/issues). Issues are public, so leave out private code and credentials. To change a principle or add a skill, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Copyright 2026 Gregory B. Chambers.

- **Code** is under [Apache 2.0](LICENSE): `build.py`, `templates/`, `evals/`, `.github/` and `.claude-plugin/`.
- **Text** is under [CC BY 4.0](LICENSE-CC-BY-4.0): everything else, including the principles, `profiles/`, `phases/`, `skills/` and `pages/`. If you share it or a version of it, credit Gregory B. Chambers, link to this repository and the license, and say what you changed.
