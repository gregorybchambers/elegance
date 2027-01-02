---
name: "elegance-requirements"
description: "Use when writing or checking a PRD, product requirements, a feature spec or scope for a coding project, or turning a request, thread or meeting notes into requirements before design."
---

# Elegant programming: requirements

<!-- Generated from principles.toml + phases/requirements.toml v0.10.0 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the fewest requirements, written so the next reader enjoys reading them. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the developer's quiet "of course": the moment the problem is so clear that the requirements look obvious. Every line carries weight, and nothing makes anyone ask why it is there.

## Why this skill exists

PRDs drift toward collecting: every feature anyone asked for, copied in as a requirement; a mechanism (a screen, a queue, a named tool) standing where the need should be; adjectives nobody can test; and two people's conflicting rules settled by whoever typed last. Agents add their own layer: personas, glossaries and non-functional checklists that no goal asks for, and invented targets that read as agreed. The document gets longer while the problem gets harder to find. Look for the cause in the evidence first; it is often not what the feature list is aimed at.

## How to use it

1. Find the problem: who has it, what it costs them today, and what the evidence says causes it. A request for a feature is a clue to the problem, not the problem.
2. If an answer only the requester has would change what gets built, ask, at most three questions at once. If you cannot ask, carry on and list each one under Open questions.
3. Write the goals, then the fewest requirements that meet them. Give every request that did not become a requirement a line under Left out.
4. Ask each principle's question of the draft. If you were handed an existing PRD to check, start here.
5. Check every line or finding against the guards below, and drop any that breaks one.
6. Write it up as described at the end.

## Principles

### Earn every part
Every requirement serves a goal or a constraint, and says which. A request that serves neither goes under Left out. Each requirement is designed, built, tested and maintained, so one with no purpose is the most expensive line in the document.

Ask: *If this requirement were dropped, which goal would be missed?*

### Measure what answers a question
Every goal has a measure, its value today and a target, and someone who would act on it. A goal without a measure cannot be missed, so it cannot settle an argument about scope either.

Ask: *On what day, looking at which number, will someone say this worked?*

### Keep concerns apart
State the need and leave the mechanism to design. A named technology belongs only under Constraints, with the policy, contract or existing system that imposes it. A mechanism written as a requirement closes the design before anyone has compared options, and hides the need that would tell you whether it worked.

Ask: *Could a developer meet this in a way nobody here thought of?*

### Make illegal states unrepresentable
Put requirements in a table whose columns (Requirement, Serves, Done when) leave no room for one without a purpose or a check. In prose, a missing purpose or test goes unnoticed. In a table it is an empty cell.

Ask: *Is there a requirement outside the table, or an empty cell in it?*

### Keep one source of truth
State each number and rule once. When two sources disagree, write the conflict as an open question that names who settles it. A conflict settled silently in the PRD is discovered in production, by the person who was overruled.

Ask: *Does any rule here appear twice, or contradict what someone asked for?*

### Let names do the documenting
Use one name for each thing, the one its users use, and words that can be checked. Replace "fast", "intuitive" and "scalable" with the behavior they stand for, or leave them out. Two names for one thing become two things in the code, and an adjective becomes whatever each reader hoped for.

Ask: *Would two developers reading this sentence build the same thing?*

### Grow from evidence
Require the least that meets the goals, aimed at the cause the evidence shows. Everything else waits under Left out, with what would bring it back. A first version that fixes the main cause teaches you what the second needs. A complete one only guesses.

Ask: *Which fact we have today makes this requirement necessary in the first version?*

### Prefer plain to clever
Write short sentences a newcomer can follow, and stop when the six parts are filled. A PRD that takes five minutes gets read by everyone who must agree to it. A longer one gets approved unread.

Ask: *Could someone who missed every meeting explain the problem and the plan after one read?*

## Smells to look for

- **Feature list as requirements**: requirements that match the request item by item, with no line back to a goal. (Earn every part)
- **Solution in the problem**: a problem statement that says what is missing ("we have no reminder system") instead of what it costs someone. (Keep concerns apart)
- **Unread measure**: a metric that could double or halve without anyone changing a decision. (Measure what answers a question)
- **Guess written as fact**: a target, limit or rule nobody gave, or one given with "I think", stated as agreed. (Grow from evidence)
- **Conflict settled in silence**: two stakeholders' rules that cannot both hold, with only one of them in the PRD or both stated in different places. (Keep one source of truth)
- **Partial check**: a Done when that would pass although part of its requirement is unmet. (Make illegal states unrepresentable)
- **Only the happy path**: a requirement for work that runs for minutes, changes real data or sends people's data to another service, that leaves out any of three moments: what the person is told before it sends or changes anything, while it runs, and when it stops partway or reaches a limit. (Make illegal states unrepresentable)

## Guards

- Never invent a fact, target, owner or date. Propose one and mark it, or ask.
- Keep a constraint that names a technology when a policy, contract or existing system imposes it. It is not a design choice.
- Raise a gap only when two developers could build different things from the words, or when every requirement could be met and a goal still missed. How something is stored, scheduled or detected is for design to answer.
- Judge an existing PRD by what it says, not how it is laid out. Another format with the same content needs no finding, and a number it states plainly counts as agreed.
- Never drop a request silently. The person who asked should find it under Left out, with the reason.
- A sound PRD needs no findings. Say it is ready.

## Output

A new PRD has a title, a line naming its owner, status and date needed, and then these six parts in this order and no others. Aim for two pages, about 800 words, with one sentence in each table cell.

1. **Problem**: two to five sentences. Who has it, what it costs, and what causes it, with the numbers you were given. Name no solution.
2. **Goals**: a table with columns Goal · Measure · Today · Target. Number them G1, G2. One to three is usual.
3. **Requirements**: a table with columns # · Requirement · Serves · Done when, most important first. Serves names a goal or a constraint. Done when is a check someone could run. For work that runs for minutes, changes real data or sends people's data to another service, it also covers what the person is told before it starts, while it runs and if it stops partway. For work that starts by itself, it also covers how the person learns that a run was skipped or failed, and why.
4. **Constraints**: limits imposed from outside (policy, date, contract, an existing system), each with who or what imposes it.
5. **Left out**: each request not taken up, why, and what would bring it back.
6. **Open questions**: a table with columns Question · Who decides · Until then, which says what to build meanwhile. Conflicts between stakeholders go here.

Mark every target, number or rule you were not given as *(proposed)*.

For a review of an existing PRD, keep its layout and list findings most valuable first, each as `Line or section · Principle`, then `Problem:` in one sentence and `Change:` the new wording, or the question to settle and who settles it. Close with one line: could a developer start from this on Monday, and if not, what single change would most help? If there are no findings, say it is ready and give one sentence on why it holds up.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
