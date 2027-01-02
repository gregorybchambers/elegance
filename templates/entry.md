---
name: "elegance"
description: "Use when the user names elegance on its own ('/elegance', 'use elegance here', 'make this elegant') without saying which elegance skill. Finds the one that fits the work at hand and follows it."
---

# Elegance

<!-- Generated from templates/entry.md and each skill's description, v{version}, by build.py. Edit the source, not this file. -->

Find the elegance skill that fits the work at hand, then do the work with it. This skill only chooses. The principles and the output format are in the one you choose.

## Skills

{skills}

## Choose

1. **Find the work.** Use the first of these that settles it: what the user asked for along with this skill, what this conversation is working on, the uncommitted changes, this branch's changes against its base, the files in the folder.
2. **Match the stage the work has reached.** An idea or a list of wants, a design not yet built, a screen or prompt people use, changed code, and a page for readers each have their own skill. Go by what the work is, not by file type: a design written in Markdown is a design.
3. **Match the platform.** Where a `-fabric`, `-data` or `-powerbi` skill fits, use it in place of the general one. Fabric work takes `-fabric` even when it is a notebook or SQL. What a Power BI page shows its readers takes `-powerbi`; its model, measures and files in a code review take `-fabric`.
4. **When more than one still fits,** use the one for what the user is about to do next, and offer the other in one closing line. Use two only when the user asked for both, or when the change itself holds both kinds of work, such as application code and a dbt model. Then give each part to its own skill and write one report.
5. **When none fits,** say so and carry on without one. When there is no work to find, or two choices would lead to different work and nothing settles it, ask one question that names the likely choices.

## Do the work

1. Load the chosen skill by name with your skill tool. If you have no such tool, read `../<skill name>/SKILL.md`. If it is not installed, tell the user which one to install.
2. Say which skill you chose and why in one line, so a wrong choice is easy to correct.
3. Follow that skill from start to finish. When the user gave no instruction, check what is there and report; leave the files as they are. When they asked for something to be written or built, do that, then check your own result against the skill before handing it over.
