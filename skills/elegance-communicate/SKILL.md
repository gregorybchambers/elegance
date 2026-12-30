---
name: "elegance-communicate"
description: "Use when writing or checking documentation for people who use a GitHub repository, tool or app (README, quick start, user guide), the messages it prints on screen, or a short decision brief about a coding project."
---

# Elegant programming: communicate

<!-- Generated from principles.toml + phases/communicate.toml v0.4.0 by build.py. Edit the source, not this file. -->

Elegance is the most understanding given with the least reading, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the newcomer's quiet "of course": the moment the first command works, the screen shows what the page said it would, and the next step is already obvious.

## Why this skill exists

Agents documenting a repository drift toward describing the code: a badge row, a feature list, a folder tree, an architecture section, every flag in a table, and an install step that assumes the reader has already cloned it. They write commands they never ran and output they imagined. The questions a newcomer arrives with go unanswered: is this for me, what does it need, what will it do to my files or account, and how do I know it worked? Or the page opens on its own vocabulary, before saying why any of it matters. Read each page as someone who found the repository a minute ago and has not decided to trust it.

## How to use it

1. Name the expected reader, what they already know, and what they want to do or decide. People who will use the project get user documentation; people who must choose something get a decision brief. Follow that structure under Output.
2. Learn the project from what it does. Read the entry points, options, configuration, error messages and existing docs, then run the quick start from a clean copy where that is safe. Prefer a demo, sample data or a dry run. Try the instructions for contributors too, and check that each result is the one the page describes: a command can finish without an error and still not do its job. List the options and outside services you find in the code, and check where the docs explain each one. Look for evidence of what it has really been run with: tests, sample files, the changelog, and what the owner tells you.
3. Keep the real commands and output as you go, and note where the existing docs and the code disagree.
4. Draft the document, or reshape the one you were given, into its structure under Output.
5. Ask each principle's question of the draft. Each answer either confirms a part, moves it, or removes it.
6. Check every change against the guards below, and drop any that breaks one.
7. Deliver it, and say in your reply which steps you ran, which you did not, and what the owner must settle. When asked only to review, report findings instead, as described at the end.

## Principles

### Earn every part
Every section, badge, table and picture helps a reader decide whether to use the project, use it, or recover when it fails. A newcomer gives the page a minute. Whatever does not help them uses up the time for what would.

Ask: *What would a reader fail to do if this were gone?*

### Measure what answers a question
Give the numbers a reader plans around (how long, how much, how many, what limit), and say where each came from. "Fast" and "large" tell nobody whether to start this before lunch. A number does.

Ask: *Would a reader do something differently because of this number?*

### Make modules deep
The front page is a small interface to the whole project: a reader who stops after the quick start has a real result, and everything deeper is one link away. Most readers never get past the first page. It has to be useful to them alone.

Ask: *If a reader stops after the quick start, what do they have?*

### Keep concerns apart
Keep learning (quick start), doing (step by step), looking up (tables) and background (why it works this way) in separate places, and keep notes for contributors out of notes for users. Someone in the middle of a task has to climb over an explanation; someone curious loses the thread among commands.

Ask: *Does this section serve one reader doing one thing?*

### Make illegal states unrepresentable
Order and word the steps so the safe path is the only one a reader can follow by copying: practice before real data, the warning before the command, and no placeholder that runs as typed. People copy the first command they see and read the paragraph after it later, if at all.

Ask: *What happens if someone copies only the commands, in order?*

### Keep one source of truth
Take commands, options, defaults and messages from the code or a real run, state each once, and link to its home instead of copying it. The code changes and the copy does not, and the reader finds out at the worst step.

Ask: *Did this come from running the project, or from memory?*

### Keep behavior local
Each task reads on its own: what it needs, its steps, its warning and what success looks like are together. Readers arrive from a search result or a link, in the middle of the page, with something half done.

Ask: *Could someone land on this section from a search and finish it?*

### Let names do the documenting
Headings say what the reader wants in the reader's words ("Undo a run"), and labels, commands and messages match the screen exactly. Readers scan headings for their own problem, then scan the screen for the word you used.

Ask: *Could a reader find their task from the headings alone?*

### Grow from evidence
Document what the project does today and the tasks people do now. Answer the errors that really occur, and leave plans to the issue tracker. A promised feature reads as a present one, and each imagined question hides a real one.

Ask: *Who needs this today, and have I seen it work?*

### Prefer plain to clever
Everyday words, short sentences and one action per step. Explain a term the first time a reader cannot avoid it. The reader may be new to the terminal, tired, or reading in a second language, and the page has no one to ask.

Ask: *Could someone who has never seen this project follow it on their own?*

## Smells to look for

- **No way in**: the first command assumes the reader has already cloned, installed or configured something the page has not mentioned. (Make modules deep)
- **Warning after the command**: a step that deletes, pays, sends or overwrites, with its caution beneath it or in another section. (Make illegal states unrepresentable)
- **Steps with no sign of success**: a command with nothing saying what appears when it worked. (Keep behavior local)
- **File without a folder**: a message or step that names a file the reader must open, but not the folder it is in. (Keep behavior local)
- **Imagined output**: sample output, flags, paths or defaults that the code does not produce. (Keep one source of truth)
- **The code tour**: folder trees, class names or design notes between the reader and their first result. (Keep concerns apart)
- **Praise in place of purpose**: "powerful", "seamless" or "blazing fast" where the page should say what it does and for whom. (Earn every part)
- **Abrupt start**: a section, term or metaphor that arrives before the reader knows why they need it; one sentence tying it to what they just read is usually enough. (Prefer plain to clever)
- **Benefit without a source**: a method or way of working recommended on the author's word, where a newcomer would ask "says who?". (Grow from evidence)
- **Option nobody would find**: an option that solves a problem readers meet, or sends data somewhere new, that the front page leaves out or only names in passing. (Let names do the documenting)
- **Untold testing**: a page that says what the project should work with, but not what it has been tested with. (Grow from evidence)
- **Hidden cost**: a paid account, a daily limit, a long wait or a change to real data that the reader meets partway through. (Keep behavior local)
- **Ask without an owner**: in a brief, "we should decide" or a decision with no owner or due date. (Make illegal states unrepresentable)

## Guards

- Never change a number, finding or recommendation to make the story tidier. Change how it is said, not what the data says.
- Keep uncertainty that is real and say how large it is. Remove only hedging that carries no information.
- Respect the audience, length and format the author named. Do not turn a five-minute update into a report.
- Recommend options, owners and dates only from what you were told. Leave a cell marked to be filled in rather than inventing a name or a date.
- Describe only commands, screens and output you ran, read in the code or were given. Never present imagined output as real.
- Cite only a source you opened or were given, for only what it found, and name a limit that would change how far a reader trusts it. If you have none, leave the claim out or mark it "[source to confirm]".
- Run only what is safe: a demo, a dry run or a throwaway copy. Never log in, pay, publish, or change a real account or real files just to document a step. Mark that step "[to confirm]" instead.
- Keep license text, disclaimers, required terms, security notices and credits word for word. Move them only if they stay as easy to find.
- Where the docs and the code disagree, describe what the code does and report the mismatch. Do not change the code to match the page.
- Keep tokens, private names, personal paths and real user data out of examples and screenshots.
- Keep the project's own voice, and any section its readers rely on. The structure is a guide, not a checklist: a small project needs fewer parts, so report a missing one only when a reader would get stuck without it. A page that already gets a newcomer to a first result needs no findings. Say so.

## Output

### User documentation

For a repository this is `README.md`, its front page. Aim for 800 words of plain language, saying each fact once and not counting license or required terms. Count them: past 1,000, move the step-by-step tasks to a page under `docs/` and link to each one. Use this order:

1. **Purpose**: one sentence saying what it does and for whom. Then why it matters: the problem, what it costs the reader today, and which decision it helps the reader make better, or which task it makes easier. Then what it does not do, and anything a reader must know before trusting it (unofficial, experimental, changes real data). When the value is a claim a reader could fairly doubt (a method, a standard, a way of working), back it with two or three sources, each with what it found and what that means for this reader. A tool whose use is plain needs none.
2. **Before you start**: what the reader needs (versions, accounts, cost, time), what it depends on outside itself, and what it reads, changes or sends. Say which services, formats or systems it has been tested with, and how. If you can't tell, ask the owner.
3. **Quick start**: at most five numbered steps from nothing installed, including getting the code, to a first result worth seeing. Use the safest route the project has. Show the real output, shortened if long.
4. **Step by step**: one section per task, headed as the reader would say it ("Undo a run"). Number the steps, one action each, with commands ready to copy and on-screen labels exact and in bold. Put a warning before the step it is about. End each task with **You should see:** and what appears when it worked. Cover the three to five tasks readers do most.
5. **What you see and can do**: a table of commands or screens with what each does and what it changes; the options readers really use; and the files or results it produces, with where to find them and how to read them. For a visual interface, add a screenshot with alt text for each screen that matters. For an option that is off by default, say when to turn it on and what it sends or changes.
6. **When something goes wrong**: the messages and surprises readers meet, quoted as they appear, each with what it means and what to do. Include how to stop, resume and undo.
7. **Get help**: where to ask, what to expect, and what never to post. Then link the contributing, security and license files.

Explain the few points this reader is likely to get wrong (what a result does not mean, when not to follow it, a familiar word used in a special way) where they first matter, and leave out what they already know.

Notes for contributors (design, tests, releases) belong in `CONTRIBUTING.md` or `docs/`, not here. Mark a missing contact or fact "[to fill in]" and a command or screen the reader needs but you have not seen "[to confirm]". Everything else you did not check goes in your reply, not on the page: a page full of markers is a draft the reader cannot trust.

### Messages on screen

For the text a program prints while someone uses it:

1. Say what happened, what it changed, and what to do next.
2. Name every file by a path that works from where the reader ran the command, with the folder they really chose, each time it is mentioned.
3. Give each file the reader must open its own line, with what to do there.
4. Change only the wording, never the results, and update any sample output in the docs to match.

### Decision brief

For an issue, a pull request or a message to people who must choose. Aim for one screen:

1. **Bottom line**: two or three sentences saying what is happening, what it means, and what you need from whom by when.
2. **Decisions**: a table with columns Decision · Options · Recommendation · Owner · Due · Status.
3. **Evidence**: what was observed and where (a test, a run, an issue), kept apart from what you infer. Label figures from a trial or sample as provisional.

### Review

Open with the verdict in one sentence: ready, or what must change first. A finding names the step where this reader, following the page as written, gets stuck, is misled or loses something. A tip the page could also give, or a point it already answers elsewhere, is not a finding.

List findings most valuable first, each as `Section · Principle`, then `Problem:` in one sentence and `Change:` the concrete rewrite, quoting the new heading, step or sentence. List faults in the program itself separately, one line each. Close with one line: could a newcomer finish the quick start without help (or, for a brief, could the owner decide from the first screen), and if not, what single change would most help? If there are no findings, say so and give one sentence on why it works. Then at most one sentence naming what you could not check.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
- `references/sources.md`: the official pages behind the platform guidance here. Read it when you cite a platform claim.
