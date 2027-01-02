---
name: "elegance-communicate-fabric"
description: "Use when writing or checking a Fabric stakeholder report-out or pre-build decision brief, or an end-user guide to a Fabric or Power BI report or app: purpose, dependencies, quick start, step-by-steps."
---

# Elegant Fabric analytics: communicate

<!-- Generated from principles.toml + profiles/data.toml + profiles/fabric.toml + phases/communicate.toml v0.10.0 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the least mechanism, written so the next reader enjoys reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the stakeholder's quiet "of course": the moment the first screen makes the situation look simple and the ask look obvious. Every chart carries weight, every ask has an owner, and nothing makes the reader hunt for what you need from them.

## Why this skill exists

Agents writing report-out notebooks drift toward the order they worked in: setup and method first, every chart they made along the way, findings as topic headings, and the asks in the last paragraph as "we should consider" with no owner. They re-sum columns in pandas instead of reading the semantic model, so the numbers differ from the dashboard by a little, and that little takes over the meeting. Before build they either wait for a model that does not exist yet, or present dry-run figures as if they were final. Read each report-out as the stakeholder who has two minutes and must leave knowing what is asked of them.

## How to use it

1. Name the audience and the one thing they must decide, do or know after reading. If you cannot say it in a sentence, that is the first problem to solve, before any chart.
2. Pick the deliverable. Readers who must decide something get a report-out. Readers who will use a report, app or notebook themselves get an end-user guide: skip step 3 and follow that structure under Output.
3. For a report-out, say whether this comes before build (a decision brief on a design, dry run, sample or test) or after (a report on built data). Before build, every figure is provisional: label it with the run it came from.
4. Draft the deliverable, or reshape the one you were given, into its structure under Output.
5. Ask each principle's question of the draft. Each answer either confirms a part, moves it to the appendix, or removes it.
6. Check every change against the guards below, and drop any that breaks one.
7. Deliver it. When asked only to review one, report findings instead, as described at the end.

## Principles

### Earn every part
Every chart, table and paragraph supports a finding or a decision. Anything that supports neither moves to the appendix or goes. Each extra chart spends the reader's attention, and attention runs out before the asks are reached.

Ask: *Which finding or decision does this chart support, and what is its so what?*

### Measure what answers a question
Every number shown answers a question that one of the decisions raises, and the report-out says which. Numbers without a question invite the reader to find their own story in them, and the meeting goes there instead.

Ask: *Which decision does this number inform?*

### Make modules deep
The first screen is a small interface over a large analysis: a reader who stops after the bottom line and the decisions table still knows what happened and what is asked of them. Most stakeholders read the top and skim the rest. Whatever they need must be where they actually read.

Ask: *If a stakeholder reads only the first screen, do they know what you need from them, and by when?*

### Keep concerns apart
Keep what was observed (the data shows) apart from what is inferred (we conclude, because) and from what is recommended (we propose). When measurement and judgment are mixed, readers either trust the judgment as fact or distrust the facts as opinion.

Ask: *Can the reader tell which statements are measured, which are judgment and which are asks?*

### Make illegal states unrepresentable
Put every ask in the decisions table, whose columns (decision, options, recommendation, owner, due, status) make an ownerless or undated ask impossible to write. An ask in prose has no owner by default, and an ask with no owner is not made.

Ask: *Is there an ask outside the decisions table, or a row with an empty owner or due date?*

### Keep one source of truth
Every number comes from the semantic model the dashboards use, read in the notebook through semantic link (sempy.fabric.evaluate_measure or evaluate_dax), and each definition points to the measure in that model instead of restating it. Before the model exists, a number comes from a named dry run, sample or test, is labeled provisional, and names the measure that will replace it. A report-out that disagrees with the dashboard by a few dollars spends the meeting on reconciliation instead of the decision.

Ask: *Would this number match the Power BI report to the cent, and which measure defines it (or, before build, will define it)?*

### Keep behavior local
Each finding reads on its own: its claim in the heading, its evidence beneath, and its caveat beside it, with no need to scroll back for context. Readers jump to the section that concerns them. Context that lives three sections up does not travel with them.

Ask: *Could a reader jump straight to this section and understand it?*

### Let names do the documenting
Headings and chart titles state the finding as a sentence ("West caused November's decline"), not the topic ("Regional revenue"). Labels use business terms, not column names. Readers skim headings. A topic heading makes them read the chart to learn what you already know.

Ask: *Could a reader get the whole story from the headings alone?*

### Grow from evidence
Recommend only what the evidence shown supports, and say how strong it is. Where the evidence is thin, propose the smallest step that would settle the question, such as a dry run, a sample or a test, and make running it a row in the decisions table. A confident recommendation on weak evidence is a decision made by the author, not the owner.

Ask: *Which evidence in this report-out supports this recommendation, and is it enough?*

### Prefer plain to clever
Plain words and plain charts: a sorted bar or a line beats a dual axis, a gauge or a pie with eight slices, and a sentence beats a symbol. The busiest stakeholder reads this between meetings. Anything they must decode, they skip.

Ask: *Could the busiest stakeholder read this in two minutes and repeat the ask?*

### Declare the grain
Every number states what it counts, over what period and with what filter, beside the number: "net revenue, completed orders, Nov 1 to 30, excluding test accounts". A number without its scope is read with whatever scope the reader assumes, and two readers assume differently.

Ask: *Does each number say what it counts, over what period, and with what filters?*

### Make reruns safe
The report-out takes its as-of date as a parameter and states it at the top, so rerunning it shows the numbers the stakeholders decided on, not whatever the data says today. A report-out is a record of what people saw when they decided. If it silently changes, the record is gone.

Ask: *If someone reruns this next month, will it show the numbers that were decided on?*

### Serve gold, not bronze
Report-outs read the semantic model, or gold where the model has no measure yet, never bronze, silver or a hand-cleaned frame. Before build, a dry run on a sample is the exception: its figures say so beside them. Cleaning done inside a report-out is cleaning nobody else gets, so its numbers cannot be reproduced anywhere else.

Ask: *Does any number here come from bronze, silver or data cleaned inside this notebook?*

### Fail loudly, not slowly
State data gaps, late loads and known issues at the top, beside the numbers they affect, rather than in a footnote. A caveat the reader meets after deciding is a correction, not a caveat.

Ask: *If a number here is incomplete, would the reader see it before acting on it?*

## Smells to look for

- **Chart without a so what**: a chart or table with a topic title and no sentence saying what it shows or why it matters. (Earn every part)
- **Bottom line at the bottom**: the report-out opens with setup, imports, method or exploration before the conclusion and the asks. (Make modules deep)
- **Decision buried in prose**: an ask or decision mentioned in a paragraph or a chart caption instead of a row in the decisions table. (Make illegal states unrepresentable)
- **Ownerless ask**: "we need to decide", "someone should", or a decisions row with no owner or due date. (Make illegal states unrepresentable)
- **Inference written as fact**: "because", "driven by" or "caused" with no evidence shown, or judgment mixed into the same sentence as a measurement. (Keep concerns apart)
- **Provisional figure shown as final**: a number from a dry run, sample, test or estimate with no label naming its source and saying the built model must confirm it. (Keep concerns apart)
- **Re-summed numbers**: totals or rates computed in the notebook when a governed measure already defines them. (Keep one source of truth)
- **Numbers without scope**: a figure with no period, as-of date or filter stated beside it. (Declare the grain)
- **Code in the reader's path**: visible code, warnings or raw table dumps between the reader and the findings. (Prefer plain to clever)
- **Notebook shared as the report**: stakeholders given the working notebook with code cells expanded, instead of inputs hidden or the notebook published in an org app. (Prefer plain to clever)

## Guards

- Never change a number, finding or recommendation to make the story tidier. Change how it is said, not what the data says.
- Keep uncertainty that is real and say how large it is. Remove only hedging that carries no information.
- Respect the audience, length and format the author named. Do not turn a five-minute update into a report.
- Recommend options, owners and dates only from what you were told. Leave a cell marked to be filled in rather than inventing a name or a date.
- A report-out that already leads with the bottom line and puts every ask in the table needs no findings. Say so.
- In a guide, describe only the screens, labels and steps you were given or have seen. A step that does not match the screen costs the reader's trust in every other step.
- Cell outputs are visible to anyone who can open the notebook, whatever their access to the underlying data. Check that a shared report-out shows nothing its readers may not see.
- Semantic link is built into the default Fabric runtime (1.2 and later), so a report-out needs no %pip install to read measures.
- Put a guide where its readers already are: the app's support site link, and Help tooltips on the visuals people ask about. A report's own contact does not carry into a published app, so name the contact in the guide.

## Output

### Report-out

Build it in this order:

1. **Bottom line** (the first markdown cell): two to four sentences saying what happened, what it means, and what you need from whom by when, with the as-of date (write "as of [date to fill in]" when you were not given one). Before build, say in the same lines that the figures are provisional and what the build must confirm.
2. **Decisions**: one table, one row per ask, with columns Decision · Options · Recommendation · Owner · Due · Status (Open, Decided or Deferred). A decision already made stays as a Decided row so the record is in one place.
3. **Findings**: one section per finding. The heading states the finding as a sentence. Beneath it: the evidence (one chart or small table) with a one-line "so what", then **Observed** (what the data shows, and from which source: a model measure, or before build the dry run, sample or test and its date), **Inferred** (what you conclude, and why), and any caveat that affects it.
4. **Definitions**: each measure shown, with its name, its one-line meaning and where it is defined.
5. **Appendix**: method, code and detail tables, collapsed.

For a review of an existing report-out, list findings most valuable first, each as `Cell or section · Principle`, then `Problem:` in one sentence and `Change:` the concrete rewrite, quoting the new heading or sentence. Close with one line: could the busiest stakeholder act on this from the first screen, and if not, what single change would most help? If there are no findings, say so and give one sentence on why it works.

### End-user guide

Write it for someone opening the report for the first time, in everyday words ("filter", not "slicer"). Aim for 800 words, saying each fact once, in the part where the reader needs it. Use this order:

1. **Purpose**: two or three sentences saying who it is for, which questions it answers, and what it must not be used for.
2. **Before you start**: what the reader needs (the app, access and how to ask for it) and what the numbers depend on (the source in business terms, when it updates, what arrives late).
3. **Quick start**: at most five numbered steps from opening it to a first useful answer.
4. **Step by step**: one section per task, headed as the reader would say it ("See last month only"). Number the steps, one action each, with on-screen labels exact and in bold. End each task with **You should see:** and what the screen shows when it worked. Cover the three to five tasks readers do most; the quick start is not repeated here.
5. **What you see and can do**: a table of pages with the question each answers, a table of controls (filters, buttons, exports) with where each is and what it does, then each number in one plain sentence with its caveat beside it.
6. **When a number looks wrong**: the questions readers really ask, each answered with the reason and what to do.
7. **Get help**: who to ask about the numbers and who grants access.

In a guide, a part earns its place by helping with a reader's task, and there is no decisions table. Leave out how the data is built and secured; say what it means for the reader instead ("you see only your own region"). Mark a missing contact or definition "[to fill in]" and a screen detail you assumed "[to confirm]", and list both in your reply.

For a review of an existing guide, report findings in the same form, and close by saying whether a first-time reader could finish the quick start without help.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
- `references/sources.md`: the official pages behind the platform guidance here. Read it when you cite a platform claim.
