---
name: "elegance-review"
description: "Use when asked to review, check or finish code, a diff or a pull request, including a plain 'review this before I merge'. Checks it against the elegant programming principles and reports what to delete, merge, rename or simplify."
---

# Elegant programming: review

<!-- Generated from principles.toml + phases/review.toml v0.5.1 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the reader's quiet "of course": the moment the shape of the code makes the problem look simple. Every part carries weight, nothing surprises, and nothing makes the reader ask why it is there.

## Why this skill exists

Code written by agents drifts toward inelegance in predictable ways: defensive checks for states that cannot happen, wrapper layers that forward one call, comments that narrate the line beneath them, and options nobody asked for. Each looks harmless alone; together they bury the problem the code solves. Your own fresh code is the likeliest place to find them, so read it as its next maintainer would.

## How to use it

1. Get the change: the diff against the base branch, or the files you were pointed at. Judge the changed lines, reading only as much surrounding code as you need to judge them. Do not audit untouched code.
2. Read the change once to understand what it is for. Then ask each principle's question of it.
3. Check every candidate finding against the guards below, and drop any that breaks one.
4. Prefer findings that delete, merge or inline. A suggested change that adds code must make the result clearer or stop wrong input from passing unnoticed, and should say how.
5. Report as described at the end.

## Principles

### Earn every part
Every class, layer, option and file traces back to a real requirement. Accidental complexity is paid for by every future reader and every future change, long after the author has forgotten why it was added.

Ask: *If I delete this, which requirement breaks?*

### Measure what answers a question
Every test, metric, log and dashboard traces to a question, and every question to a goal someone holds. A measure nobody would act on costs effort to collect, attention to read, and trust when it disagrees with one that matters.

Ask: *Which question does this test or metric answer, and whose goal does it serve?*

### Make modules deep
A unit should hide much more than it costs to learn. Pass-through wrappers hide nothing. The interface is the part everyone pays for. Depth is what they get in return.

Ask: *Does this interface spare its callers more than it asks of them?*

### Keep concerns apart
A rule lives apart from the code that fetches its inputs and the code that shows, saves or sends its result, even when one function would be quicker to write. Intertwined concerns cannot be changed, tested or reused one at a time.

Ask: *Can I test each decision here without fetching or sending anything?*

### Make illegal states unrepresentable
State rules in types and schemas at the boundary, so defensive checks do not spread through the code. A check repeated in ten places is a rule stated ten times, and one of them will drift.

Ask: *Could a type or schema make this check impossible to need?*

### Keep one source of truth
Each fact lives in one place, and everything else derives from it. Two copies of a fact are a future disagreement.

Ask: *If this fact changes, how many places must change with it?*

### Keep behavior local
A reader can understand a unit by reading it, without chasing registries, decorators or distant configuration. Every hop to another file costs attention, and attention is what reviews run out of first.

Ask: *Can I understand this without opening another file?*

### Let names do the documenting
Names explain what the code does. Comments are kept for why: a constraint, a trade-off, a surprise. A comment that restates the code doubles the reading and will go stale first.

Ask: *Does any comment here say what the code already says?*

### Grow from evidence
Build the simple version that works now. Add generality when a second real case arrives, not before. Speculative options are guesses about the future, and each one is a branch every reader must hold in mind.

Ask: *Which caller needs this option today?*

### Prefer plain to clever
When a shorter version is harder to read, keep the longer one. Code is read far more often than it is written, frequently by someone tired or new.

Ask: *Could someone new to this code explain it back after one read?*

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

## Guards

- Never suggest a change that makes the code harder to read, even if it is shorter.
- Respect the codebase's existing conventions. A locally elegant change that breaks the house pattern costs more than it saves.
- Keep compatibility code that real users depend on. Remove it only where nothing outside the change calls it.
- Keep checks at true boundaries: user input, network, files and other systems' data.
- Zero findings is a good result. Do not invent findings to seem thorough.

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
