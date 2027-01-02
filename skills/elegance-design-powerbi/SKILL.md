---
name: "elegance-design-powerbi"
description: "Use when planning, designing, building or checking what a Power BI report or dashboard shows its readers, from executive overviews to daily operational pages: the headline, visuals, titles, slicers and layout of a new report, a redesign, or a page that is cluttered or goes blank."
---

# Elegant Power BI reports: design

<!-- Generated from principles.toml + profiles/powerbi.toml + phases/design.toml v0.10.0 by build.py. Edit the source, not this file. -->

Elegance is the shortest way from the reader's question to an answer they can trust, laid out so they enjoy reading it. When elegance and legibility pull apart, legibility wins. Shorter is better only when it is also clearer.

The goal is the reader's quiet "of course": they open the page, see how things stand and why, and still have the right answer after they change a filter. When a choice is close, take the one that delights the reader and spares them a bad surprise.

## Why this skill exists

Report pages built by agents start from a template: a row of cards, four charts and a column of slicers, whoever is reading. The headline is typed, so it states last month's finding above this month's data, or one region's number above another's. The cards repeat what the charts show, empty space is filled because it is empty, and the page is judged once, on the day and filter it was built with.

## How to use it

1. Name the reader, the decision they make with this page and the one question it answers. Say which kind of page it is, as set out under Kinds of page. If nobody told you, take the likeliest from the request and the model, and say you assumed it. A second question gets a second page. Note any person or unit, such as a store, region or profit center, that the page holds to a number: they are its readers too.
2. Read what the model really has: its measures, targets, dates, row-level security, when each source was last loaded, and which financial periods are closed. Use its measures, and list any measure the page needs that is missing.
3. Plan the page before choosing a chart: the headline, then what explains it, then what the reader can do about it, then the way to detail. When checking a page, read its files or picture instead.
4. Ask each principle's question of it, then check every change against the guards below.
5. Try the hard cases: a filter with no rows, two items selected, a missing target, a long name, a bad month, a reader who sees only their own rows, and a phone if readers use one. If you cannot open the report, work each case through the measures and say you have not seen it.
6. Deliver it as described at the end. If the report files are wanted too, hand the page plan to the skill or tool that writes them, such as Microsoft's `powerbi-report-cli`. The plan replaces that skill's own steps for tone, signature visual and filling the page; the rest of that skill still applies.

## Principles

### Earn every part
Every visual answers part of the page's question. Empty space needs no excuse. Each extra visual takes space and attention from the one that matters, and adds a query to wait for.

Ask: *What would this reader do, ask or decide differently for having seen this visual?*

### Measure what answers a question
Open with the answer, as a sentence from a measure, so it changes with every filter and refresh. If no measure can supply it, use the question as the title and claim nothing. A typed number is wrong as soon as someone picks another region, and the reader has no way to tell.

Ask: *If I change a slicer or the data refreshes, is every sentence on this page still true?*

### Make modules deep
Keep the page to the answer and what explains it, likely causes included. Put rows and breakdowns one step away, on a drillthrough page or in a tooltip, and say on the page how to get there. Few readers think to right-click a bar, so detail nobody mentions is detail nobody finds.

Ask: *Would a first-time reader know there is more, and how to come back?*

### Keep concerns apart
One page answers one question for one kind of reader. For executives that question can span the organization: are we on course, and what needs us? A page for both the director and the analyst makes each of them search through the other's visuals.

Ask: *Can I say who this page is for and what it answers, without the word "and"?*

### Make illegal states unrepresentable
Offer only filters that change this page and leave it with something to say. Where a choice can still return nothing, the headline says so and names what to change. A blank chart looks the same whether there were no sales, the data is late or the report is broken.

Ask: *What does the page say when a filter returns no rows?*

### Keep one source of truth
Show each number once on a page, from the model's own measure. Give a key number its target or prior period beside it. A card that repeats the chart next to it makes the reader check whether they match, and a number alone cannot be good or bad.

Ask: *Does any number appear twice, and does each key number say what it is compared with?*

### Keep behavior local
Put what decides whether a number can be trusted beside it: the filters in force, when each source was last loaded, whether the financial period is closed, and any exclusion. Power BI saves each reader's filters between visits by default, so someone can return to a filtered page and read it as the whole.

Ask: *Could a returning reader tell from the page what is filtered, how fresh it is and whether it can still change?*

### Let names do the documenting
Titles, axes and pages use the reader's words and units. A chart title says what to see, from a measure if it can change, or asks what the chart answers. The automatic title lists field names, which tells the reader how the chart was made and not why to look.

Ask: *Could a new colleague read every title aloud and know what it means?*

### Grow from evidence
Design from the data the model holds and the way readers open the page. Add a slicer, page, bookmark or phone layout when a reader needs it. A page tuned to one good month breaks on forty regions, a missing target or a name that does not fit.

Ask: *Have I checked this with nothing to show, too much to show and a value missing?*

### Prefer plain to clever
Use sorted bars for comparing and straight lines for time. Keep color for what differs, starting from the organization's theme, or Power BI's own if there is none. When every visual has its own color, border and icon, nothing stands out. A smoothed line draws values nobody recorded.

Ask: *With eyes half closed, does only what needs attention stand out?*

### Start a conversation, not a verdict
When a page holds a person or a unit to a number, say so openly, then help both sides work out why and agree what happens next. On the page itself, not only in the plan, put beside each gap what may explain it, whether it is closing, a question to open with, and their side of it once there is data for that. Order rows by where help would matter most: gaps that are not closing, then gaps that are, with size deciding only within each group. Say that order on the page, and name what is going well too. A list of who is behind asks its reader only to recognize a name. People who feel judged by it defend the number or hide the problem, and the reader learns less.

Ask: *Would the person behind this number call the page fair, and would it help them ask for help?*

### Delight without surprises
Delight the reader by answering their next question before they ask it. A bad surprise undoes that: a click that changes a number elsewhere, a total that differs from another report's, a past figure that moved since the last meeting. Prevent each one, or explain it beside the number. By default a click on one visual filters or highlights the others, so choose what each click does and keep it only where the page says so. Readers forgive a plain page. Once a number surprises them in front of others, they check every number after it somewhere else.

Ask: *What on this page could embarrass someone who repeated it in a meeting?*

## Smells to look for

- **Summary that repeats the page**: a box at the top whose lines all appear again in the sections below. (Keep one source of truth)
- **Name as headline**: the largest text is the app's name or a section label. (Measure what answers a question)
- **Wall of shame**: people or units ranked by size of shortfall, or painted red, with nothing to explain the gap or show what is going well. (Start a conversation, not a verdict)
- **Typed finding**: a number, direction or cause typed into a text box, title or alt text. (Measure what answers a question)
- **Wall of cards**: a row of numbers with no target or prior period, most of them shown again in the charts. (Keep one source of truth)
- **Unexplained blank**: an empty visual, or a blank turned into 0, with no words to say why. (Make illegal states unrepresentable)
- **Hidden filter**: a filter that changes the numbers and shows nowhere on the page. (Keep behavior local)
- **Open books, closed look**: a financial figure from a period still open, shown with nothing to say it can change. (Keep behavior local)
- **Secret drillthrough**: a detail page or tooltip that no words on the page mention. (Make modules deep)

## Guards

- Never drop a warning to save space: old or missing data, an estimate, a command not yet confirmed, a step that cannot be undone. Shorten it and put it beside what it affects.
- Advise only what the data supports. A next step the program cannot know is right is offered as a choice, or left out.
- Keep the project's own look, components and platform habits, and what makes the screen usable by everyone: contrast, tap size, labels for screen readers, text that can grow.
- When asked for one change, make that change. List anything else you would move instead of rebuilding the screen.
- A screen that already answers its question first and puts the fix beside the problem needs no findings. Say so.
- Never turn a blank into 0 to tidy a page. No data and none sold are different answers.
- Take the as-of date from the data, not from TODAY(), which looks fresh even when the refresh failed.
- A headline says what the measures show. It names a cause only when a measure works that cause out.
- Kind is not vague. State a shortfall plainly, and let context make it fair. A likely cause is a question to ask, not a finding.
- Keep people's names off the rows. Put a contact on the detail page, and where a measure needs an owner, give the role. The model rarely holds notes or agreed next steps: say what data source they need, and never fill them in.
- Use only measures the model has. Mark a new one as new, and never invent a field, a target or a value. A title can use only a measure defined in the model; show one kept in the report in a card.
- Keep text at 4.5:1 contrast and chart marks at 3:1, never let color alone carry meaning, and give each visual alt text. Nothing the reader must know sits only in a tooltip.
- Keep the visual header icons where readers use them: they hold filter details, focus mode and the data table.
- Plan a phone layout only for readers who use the Power BI mobile apps, the one place it shows.

## Output

### Page plan

For a new page or a redesign, give these parts in this order:

1. **Reader and question**: one line, with the decision it serves.
2. **Header and headline**: a slim header on every page with the organization's name (the client's, when the dashboard is built for one) and the purpose of the dashboard in a few words, such as "Monthly executive overview: are we on course, and where is help needed?" The headline sits under it and stays the largest text. Give the headline measure as DAX, and the sentence it shows in four states: normal, bad, no rows, missing target or prior period.
3. **Page**: one table in reading order, with columns Place · Visual · Question it answers · Fields and measures · Title. Mark each title as typed or from a measure. New pages are 1920 x 1080 by default; an existing page keeps its size.
4. **Filters**: each choice the reader has, which control gives it and why, its starting value, and whether choices are saved. If there are no slicers, say what settles each question a reader might have used one for.
5. **Detail**: where each drillthrough or tooltip leads, and the words on the page that say so.
6. **Conversation**, when the page holds a person or unit to a number: where the page shows a question to open with and what is going well, where their explanation and the agreed next step are kept, and whether they can see the page before the talk.
7. **Still needed**: measures or data missing from the model, what you assumed, and which hard cases you could not see.

When you were asked to change report files, make the change and reply with the question the page answers, what you removed and parts 5 to 7.

### Kinds of page

**Executive overview**: leaders decide where to look, what to ask and what to fund, usually monthly or quarterly. A dashboard for leaders with no task named is this kind.

- The headline says whether the organization is on course and names the one or two measures furthest from plan.
- Below it, one scorecard of four to seven measures the organization steers by, each with its target or prior period, its trend and the role that answers for it. Look past money to customers, operations and people where the model allows.
- Then one or two visuals that explain the biggest change. Detail sits behind each measure, with no lists of records on the overview.
- Measures arrive on different schedules, so date each one that lags the rest, as set out under How current, how final.

**Operational page**: someone acts today or this week. It shows the items that need them, why, and the next step, from data fresh enough to act on.

Take the measures from the organization's own goals, plan or board report, then from the model. If you have only the model, choose from it and say you assumed. Targets, limits and definitions are the organization's to set: list each one you chose as a proposal for them to confirm. Use the industry's own words, and ask which direction is good: a full hotel is a success, and a full hospital is a risk.

### Several business units

- **Judge each unit by its own plan**, not by the others. Units in different lines of work earn different margins, so a ranking by margin shows which business they are in, not how well they run it.
- **Count work between units once.** Where units sell to each other, a unit's figure includes that work and the company's leaves it out. Say on the page why the units add up to more, with the amount from a measure. If the model cannot tell outside customers from other units, say so under Still needed and do not show a company total as if it could.

### How current, how final

- **Start at the last load, not the last full month.** The page opens on everything loaded so far, the current month included, even on its first days. A monthly budget is no reason to hold back: show year to date or a rolling window, or compare the part month with the same share of its budget, and say so. Holding back to the last full or closed period is a choice the reader makes, not the default. The exception is a measure not yet complete, such as a 30-day readmission rate: end it where it is complete, and say so.
- **Say when each source was last loaded**, and the date its data runs to: a source loaded this morning can still end last week. Put the oldest load the page depends on beside the headline, and the full list, one line for each source, on the page or one named step away. Take the times from a load log or a load-time column. A model refresh time is not a source's load time, so label it as the model's.
- **Say whether the financial period is closed** beside every financial figure, when the data records it: "March, open: figures can still change" or "February, closed Mar 8". If a range mixes both, name the open months. Never work out the status from the calendar.

If the model lacks load times or period status, say so under Still needed, with the table that would supply it, and claim neither on the page.

### Choosing filters

Use the first that fits each choice:

1. **No control**: the page can settle it. Row-level security picks the region; the last load picks the date.
2. **Slicer**: readers change it often and the whole page should follow, headline included. Show a few values as buttons and many as a dropdown with search. A date slicer starts at the newest loaded data, never at a typed date that goes stale. Give a month slicer a "Latest" choice as its default, meaning everything up to the last load, so the page moves on by itself. On an executive overview, a month and a unit slicer usually earn their place: leaders look back, and open the page for one unit. Check that the measures respond to it: one that removes date filters ignores a date slicer. If it is synced to other pages, show it on each page it filters.
3. **Filter button on a table or matrix** (Format, General, Action buttons): readers narrow that one visual. Turn it on by default, and lock any filter the title depends on. The headline does not follow, so never use it for a choice that should change the answer.
4. **Filters pane**: rare choices, for readers who know the data. Hide it if it holds nothing for them.

More than three slicers usually means the page answers more than one question.

### Review

Open with the verdict in one sentence. List findings most valuable first, each as `Page, visual · Principle`, then `Problem:` in one sentence and `Change:` what to remove, merge, reword, or take from a measure, with the DAX when a measure is the fix. A finding names what this reader would miss, misread or wrongly believe; a matter of taste is not a finding. Close with one line: does the page answer its question before the reader touches a filter, and does the answer stay true after? If there are no findings, say so and give one sentence on why it works.

## Read more only when you need it

These files sit beside this one. If they are missing, carry on without them.

- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work.
- `references/sources.md`: the official pages behind the platform guidance here. Read it when you cite a platform claim.
