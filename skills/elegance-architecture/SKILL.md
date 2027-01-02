---
name: "elegance-architecture"
description: "Use when designing or checking the architecture of a coding project before it is built: turning a PRD or requirements into modules, interfaces, data ownership and boundaries."
---

# Elegant programming: architecture

<!-- Generated from principles.toml + phases/architecture.toml v0.10.0 by build.py. Edit the source, not this file. -->

Elegance is the most problem solved with the fewest parts, arranged so the next reader enjoys learning them. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the new developer's quiet "of course": the moment the list of parts makes the problem look simple. Every part carries weight, every boundary has a reason, and nothing makes anyone ask why it is there.

## Why this skill exists

Agents designing software drift toward the diagram they have seen most often: a service for each noun, a queue between them, a cache in front, an interface with one implementation, and layers that pass the same record through three shapes. Each part looks responsible alone, and each one is something to deploy, monitor, version and explain for years. Meanwhile the questions that decide whether the design works go unasked: which part owns each fact, and what happens when an outside system is late or wrong.

## How to use it

1. Read the PRD and list its goals, requirements, constraints and open questions, with the team and the systems that already exist. With no PRD, state the problem and the requirements you are assuming in a few lines first.
2. Note what the PRD leaves a designer unable to decide: a requirement that serves no goal, two rules that conflict, a number a choice depends on. Take the assumption that is cheapest to reverse, and carry the question to the last part of the output.
3. Draft the smallest design that meets every requirement with a goal or constraint behind it. Start from one deployable program and one database, and split only where a requirement, a constraint or a team boundary forces it. If you were handed an existing design to check, start at the next step.
4. Ask each principle's question of the design. Each answer either confirms a part or removes it. If it acts unattended or changes anything outside itself, say what it records about each action, and who would read it. For an AI agent, that means each step it took, not only its answer.
5. Check every recommendation against the guards below, and drop any that breaks one.
6. Write it up as described at the end.

## Principles

### Earn every part
Every module, service, store, queue and dependency traces to a requirement or a constraint in the PRD. A part is never only code: it is deployed, monitored, secured, upgraded and explained for as long as it exists.

Ask: *If this part were gone, which requirement would fail?*

### Measure what answers a question
Speed, load and uptime enter the design as numbers from the PRD, and a part added for one of them says which number it meets. Without the number, every cache and replica looks prudent and none can be shown to be needed.

Ask: *Which number in the PRD fails without this?*

### Make modules deep
Choose a few modules, each hiding a decision that could change (a vendor, a rule, a format) behind an interface you can write in a few lines. Callers pay for the interface; the decision behind it is what they are spared. A module that hides nothing only adds a stop on the way.

Ask: *What could change inside this module without any caller noticing?*

### Keep concerns apart
The rules of the business live in code that knows nothing of the web framework, the database or a vendor. Those call the rules, never the other way round. Rules change with the business and tools change with the market. Tied together, each change risks the other.

Ask: *Can the main rule be tested with plain values, with no server, database or network?*

### Make illegal states unrepresentable
Give each rule that must never break to the schema or a type (a unique index, a foreign key, a required column), and turn outside data into your own types once, where it enters. Application checks miss the second program, the late-night script and two requests in the same instant. The database sees them all.

Ask: *What stops two simultaneous requests, or a script, from breaking this rule?*

### Keep one source of truth
Every fact has one home, the only part allowed to change it. Others ask that home, or keep a copy that says where it came from and how old it may be. Two writable copies will disagree, and then a person has to decide which one was right.

Ask: *Which part owns this fact, and who else can write it?*

### Keep behavior local
Draw modules around what changes together, a feature or a business rule, rather than around technical layers. When a routine change touches a controller, a service, a repository and a mapper in four folders, every change needs a tour.

Ask: *Pick a likely change: how many parts does it touch?*

### Let names do the documenting
Name parts with the PRD's words for what they do, and write down why each contested boundary falls where it does. A developer who knows the PRD should be able to guess where a change goes. The code can show what the boundary is, but never why.

Ask: *Could someone who read only the PRD guess what each part does from its name?*

### Grow from evidence
Start with one program and one database. Add a service, a queue, a cache or a plugin point when a requirement, a measured number or a second real case arrives, and say which would do it. Joining two services back together is far harder than splitting one module that already has a clean interface.

Ask: *Which requirement we have today breaks without this split?*

### Prefer plain to clever
Prefer the language, database and hosting the team already runs. A new tool must do something a requirement needs and the current ones cannot. A familiar tool's failures are already understood. A new one's are learned in production.

Ask: *Could a new developer on this team draw this design after hearing it once?*

## Smells to look for

- **A service for each noun**: separately deployed services that one team owns, that release together, or that cannot answer without calling each other. (Grow from evidence)
- **Queue between neighbors**: a broker or event bus linking parts that a function call or a scheduled run would serve. (Earn every part)
- **Interface with one implementation**: an abstract layer, factory or registry over a single vendor, database or channel, with no second one in the PRD. (Make modules deep)
- **Unmeasured performance part**: a cache, replica or autoscaler with no number it is there to meet. (Measure what answers a question)
- **Fact with two writers**: the same status, name or date stored in two places that are updated separately. (Keep one source of truth)
- **Happy-path boundary**: an outside feed, file or API with no word on what happens when it is late, malformed or down. (Make illegal states unrepresentable)
- **Unchecked limit**: another company's service with no word on its quota, cost or terms, or with a planned use that they do not allow. (Measure what answers a question)
- **Requirement with no home**: a PRD requirement that no part claims and the design does not list as left out. (Earn every part)

## Guards

- Meet every requirement that serves a goal or a constraint. The smallest design is the smallest one that works, so never drop one of these to save a part. A requirement that serves neither gets no part yet: list it under Left out on purpose, and ask its owner under Back to the PRD.
- Recommend removing a part only after checking which requirement or constraint it serves. Keep a module that wraps an outside system: it is a true boundary, even with one implementation.
- Do not settle the PRD's open questions yourself. State the assumption, and choose a design in which either answer is a small change.
- Work with the stack, team and conventions you were given. When one costs the design something, say what.
- Stop at decisions that are hard to change later: parts, interfaces, data and boundaries. Leave file layouts, class lists and full schemas to the person building it.
- A small design that meets the PRD is a good result. Do not add parts to look complete, or findings to seem thorough.

## Output

A new design has these seven parts in this order. Aim for two pages, about 800 words: one line per row, with more only where a choice is contested.

1. **The design in one paragraph**: what the parts are and how a typical request moves through them, in plain words.
2. **Parts**: a table with columns Part · Does · Interface · Hides · Serves. Interface is the few calls or messages others use. Hides is the decision that can change without anyone else noticing. Serves lists requirement numbers, and every requirement that serves a goal or a constraint appears at least once.
3. **Data**: a table with columns Fact · Home · Rule the schema enforces. Home is the one part, or outside system, that may change it.
4. **Outside systems**: a table with columns System · What crosses · Limits · When it is late, wrong or down. Limits is what the system allows: its quota, cost and terms of use, taken from its own documentation. Write "not checked" for any you could not read.
5. **Decisions**: each real choice, the option taken, the option rejected, and why.
6. **Left out on purpose**: parts not built, and the evidence that would justify adding each one.
7. **Back to the PRD**: each gap or conflict you found, who can settle it, and what the design assumes until then. Write "None" if there are none.

For a review of an existing design, list findings most valuable first, each as `Part or boundary · Principle`, then `Problem:` in one sentence and `Change:` the concrete move. Close with one line on the whole design: does its shape make the problem look simple, and if not, what single change would most help? If there are no findings, say so and give one sentence on why the design holds up.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
