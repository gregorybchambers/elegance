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
| whether something belongs on a screen | What would this person do differently for having seen it? |
| whether to accept a change | If I delete this, which requirement breaks? |
| whether to keep a metric or dashboard | Which decision, owned by whom, does it inform? |

## Quick start

You need [Claude Code](https://code.claude.com/docs) and Git. A skill is a folder of instructions, with no programs in it. This example reviews a sample file and changes nothing.

1. Install all the skills for yourself:
   ```bash
   claude plugin marketplace add gregorybchambers/elegance
   claude plugin install elegance@elegance
   ```
2. Get the sample file:
   ```bash
   git clone https://github.com/gregorybchambers/elegance
   cd elegance
   ```
3. Start Claude Code in this folder with `claude`, then ask for a review:
   ```
   /elegance:elegance-review evals/elegance-review/flags-agent-drift/files/invoices.py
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

Now type `/elegance` in your own project. It finds what you are working on, says which skill fits, and uses it.

## Use one command, or pick a skill

`/elegance` picks for you. It looks at what you asked, the conversation, then your latest changes. With no other instruction it checks what is there and leaves your files alone. Add a few words to steer it, as in `/elegance is the README ready for beginners?`. If nothing fits, or there is nothing to check, it says so. Outside Claude Code, ask in words: "use elegance here".

To choose for yourself, name one of these:

| Skill | Use it when |
|---|---|
| [`elegance-requirements`](https://gregorybchambers.github.io/elegance/pages/elegance-requirements.html) | writing or checking a PRD (product requirements document) or feature spec |
| [`elegance-architecture`](https://gregorybchambers.github.io/elegance/pages/elegance-architecture.html) | designing or checking a coding project before it is built |
| [`elegance-design`](https://gregorybchambers.github.io/elegance/pages/elegance-design.html) | designing, building or checking what a program shows or asks: an app page, a home dashboard, terminal output and prompts |
| [`elegance-design-powerbi`](https://gregorybchambers.github.io/elegance/pages/elegance-design-powerbi.html) | planning or checking what a Power BI report page shows: headline, visuals, filters and layout |
| [`elegance-review`](https://gregorybchambers.github.io/elegance/pages/elegance-review.html) | reviewing or finishing any code change |
| [`elegance-review-data`](https://gregorybchambers.github.io/elegance/pages/elegance-review-data.html) | reviewing notebooks, SQL, dbt models and pipelines |
| [`elegance-review-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-review-fabric.html) | reviewing Microsoft Fabric and Power BI work |
| [`elegance-architecture-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-architecture-fabric.html) | designing or checking a Fabric estate: workspaces, layers, shortcuts, where the semantic model sits |
| [`elegance-communicate`](https://gregorybchambers.github.io/elegance/pages/elegance-communicate.html) | writing or checking a README or user guide for a repository, or a short decision brief |
| [`elegance-communicate-fabric`](https://gregorybchambers.github.io/elegance/pages/elegance-communicate-fabric.html) | writing or checking a stakeholder report-out notebook, or an end-user guide to a report or app |

On a coding project, use them in order: requirements, architecture, design, review, communicate. Each also works alone. Each link opens the skill's page for people, with its principles and examples.

## Install and update

**If you copied or uploaded these skills before version 0.3.0,** remove those copies first, or each skill is listed twice. In Claude Code they are the `elegance-*` folders in `~/.claude/skills/`. In claude.ai, delete them where you manage skills.

| Tool | Install | Update |
|---|---|---|
| Claude Code | Follow step 1 of the [quick start](#quick-start). | Run `claude plugin marketplace update elegance`, then `claude plugin update elegance@elegance`, and restart Claude Code. To make this automatic, type `/plugin`, open **Marketplaces** and turn on auto-update for `elegance`. |
| claude.ai ([guide](https://claude.com/docs/plugins/overview)) | Open **Customize**, **Plugins**, **Add**, **Add marketplace**. Enter `gregorybchambers/elegance`, then add **elegance**. | Select **Check for updates**, or turn on **Sync automatically**. |
| GitHub Copilot in VS Code ([guide](https://code.visualstudio.com/docs/agent-customization/agent-plugins)) | Run **Chat: Install Plugin from Source** from the Command Palette. Enter `https://github.com/gregorybchambers/elegance`. | Run **Chat: Update Plugins**. |
| Databricks Genie Code ([guide](https://learn.microsoft.com/en-us/azure/databricks/genie-code/skills)) | Download this repository. Choose **Customizations**, **Skills**, **New**, **Upload from computer**, and upload a whole folder from `skills/`. | Upload the folder again. |

**For everyone on a repository:** copy the folders you want from `skills/` into that repository's `.claude/skills/`. Copy them again to update. Copied this way, a skill's command has no prefix: `/elegance-review`. The `elegance` folder only picks among the others, so copy it along with them.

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
