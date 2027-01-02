---
name: "elegance-design"
description: "Use when writing or checking anything a person looks at or answers while it runs: an app or phone page, a home dashboard, or a script or command-line tool that prints progress and messages or asks questions."
---

# Elegant programming: design

<!-- Generated from principles.toml + phases/design.toml v0.10.0 by build.py. Edit the source, not this file. -->

Elegance is the shortest way from the person's question to its answer and the next step, laid out so they enjoy using it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the person's quiet "of course": they open the page or run the command, see how things stand, and their thumb or cursor is already beside what to do about it.

## Why this skill exists

Screens built by agents are usually honest and complete, and too long. The app's name sits where the answer should be. A box at the top lists every problem, then each section below reports the same problems again, two screens away from the button that fixes them. Every row gets its own card and every card its own button, whether or not anyone would press it today. In a terminal, each success prints a line, so the few items that need the person scroll away. Look for the question the person opened it with, and measure the distance to the answer.

## How to use it

1. Name who opens this, on what device, and the one or two questions they open it with. Read the data and the actions the program really has. Put this in one line of your reply, not on the screen.
2. Rank everything by those questions: the answer, what needs the person and how to act on it, everyday controls, then the rest.
3. Draft it, or take the screen you were given. Ask each principle's question of it.
4. Check every change against the guards below, and drop any that breaks one.
5. Look at it running at the size of the real device, with real or realistic data: a bad day, a day when all is well, a long name, a missing value. If you cannot run it, say so.
6. Deliver it as described at the end.

## Principles

### Earn every part
Every tile, column, label and line of output answers a question this person opens the screen with. Data is easy to show because the program has it. Each extra item pushes the one that matters further down.

Ask: *What would this person do differently for having seen this?*

### Measure what answers a question
Open with the answer: the largest text is a short sentence with today's real values. The app's name is not an answer. People open a page to learn how things stand. A title and a row of numbers leave them to work it out every time.

Ask: *If they read only the largest words, do they have their answer?*

### Make modules deep
Show the result and the next step, and keep how it was worked out one tap or one option away. Controls used every day stay in view. A person checks a result now and then, and uses it every time. A daily control behind a fold costs a tap a day.

Ask: *Is the thing they do most often visible without opening anything?*

### Keep concerns apart
Keep the waiting apart from the asking: finish the slow work, showing how far it has got, then ask every question in a row. A question in the middle of slow work ties the person to the screen, never knowing when the next one comes.

Ask: *Can they walk away while it works, and answer everything in one sitting?*

### Make illegal states unrepresentable
Offer only what fits this moment: no button that would do nothing or that nobody would press on this item now. Each needless control has to be read, ruled out and not hit by mistake.

Ask: *Would anyone press this, on this item, today?*

### Keep one source of truth
Say each fact once on a screen. Move a problem to the top instead of summarizing it there and showing it again below. A fact shown twice makes the person check whether it is one problem or two.

Ask: *Does anything here appear twice in different words?*

### Keep behavior local
Put the fix beside the problem, and join symptoms that share a cause into one item with one fix. When nothing here can fix it, say who has to do what, where. A problem in one place and its button in another leaves the person to connect them, usually by scrolling.

Ask: *Standing at this problem, can they act without looking elsewhere?*

### Let names do the documenting
Use the person's words. A button says what will happen, a message says what did, and no id, code or field name from the system shows. A label that needs explaining gets pressed by guesswork, or not at all.

Ask: *Could someone else in the house use this and never have to ask what a word means?*

### Grow from evidence
Design for the data the program really gets, and judge it running at real size. Add a filter, tab or setting when the list or a second person needs it. A layout that looks right with tidy samples breaks on a long name, an empty list or a value that never came.

Ask: *Have I seen this with a long name, nothing to show and a missing value?*

### Prefer plain to clever
Use plain rows and the device's own controls, and let normal things be quiet. Boxes, color and bold mark what differs. When every row is a card and every card has color, nothing stands out.

Ask: *With eyes half closed, does only what needs attention stand out?*

## Smells to look for

- **Summary that repeats the page**: a box at the top whose lines all appear again in the sections below. (Keep one source of truth)
- **Name as headline**: the largest text is the app's name or a section label. (Measure what answers a question)
- **Problem and fix far apart**: a warning with no control or next step beside it, while the control sits in another section. (Keep behavior local)
- **The same button on every row**: a repeated control that makes sense for only some of the rows. (Make illegal states unrepresentable)
- **A line for every success**: output that prints each item that went well, so the exceptions scroll away. (Prefer plain to clever)
- **Question without a reason**: a prompt that offers choices but not why the program could not decide. (Let names do the documenting)

## Guards

- Never drop a warning to save space: old or missing data, an estimate, a command not yet confirmed, a step that cannot be undone. Shorten it and put it beside what it affects.
- Advise only what the data supports. A next step the program cannot know is right is offered as a choice, or left out.
- Keep the project's own look, components and platform habits, and what makes the screen usable by everyone: contrast, tap size, labels for screen readers, text that can grow.
- When asked for one change, make that change. List anything else you would move instead of rebuilding the screen.
- A screen that already answers its question first and puts the fix beside the problem needs no findings. Say so.
- Keep a confirmation before anything destructive or hard to undo, and never make such an action the headline's button.
- Quiet is not silent. A person waiting must see that work goes on, and one line must still say that all is well.

## Output

### Any screen

On the first screenful, without scrolling, the person can read the answer and take the likeliest next step. Below that, in this order: what else needs them, everyday controls, and one line for everything that is fine. Rare or destructive actions come last, folded away.

### In a terminal

1. **While it works**: anything longer than two seconds shows one line that updates in place, with how far, out of how many, and the length of any wait. When output goes to a file, print plain lines instead.
2. **Questions**: ask them together after the slow work, numbered "1 of 6". Each shows what the person has, the choices with what tells them apart, and why the program is not sure, and takes skip and stop. Save each answer as it is given.
3. **At the end**: one total for what went as expected, a line for each item that did not, what changed, and the command to continue or undo.

### Messages

Say what happened, what it changed, and what to do next. Name each file by a path that works from where the person ran the command, on its own line if they must open it. When asked only to reword messages, leave the results alone and update any sample output in the docs.

### What to hand over

When you built or changed something, reply with the question the screen answers, what you folded away or left out, and what you could not check.

For a review, open with the verdict in one sentence. List findings most valuable first, each as `Place on the screen · Principle`, then `Problem:` in one sentence and `Change:` what to move, merge, reword or remove. A finding names what this person would miss, misread or have to hunt for; a matter of taste is not a finding. Close with one line: does the first screenful answer the question, and if not, what single change would most help? If there are no findings, say so and give one sentence on why it works.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
