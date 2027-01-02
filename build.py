"""Render each listed pairing of phase and domain into a human page and an agent skill.

One more skill, `elegance`, is rendered from templates/entry.md. It lists the others by their descriptions and picks one.

The standard has one source, read in three layers:
  principles.toml         the core: principles, smells and guards
  profiles/<domain>.toml  a domain (data, fabric, powerbi), built on the core or on the profile its `extends` names
  phases/<phase>.toml     a phase of work (review, architecture, communicate), applied last

A profile or phase changes what it inherits in the same way:
  - a [[lens]] restates one inherited principle for its kind of work (any field it sets replaces the inherited one),
  - its [[principle]], [[smell]], [[guard]], [[layer]] and [[reference]] entries come after the inherited ones,
  - its other top-level keys (title, drift, ...) replace the inherited ones.

A phase's top level applies to every domain it serves. A table named for a domain ([core], [data], [fabric], [powerbi])
applies to that domain only, and its presence is what asks for the pairing: a [fabric] table in
phases/architecture.toml renders skills/elegance-architecture-fabric. Nothing else is rendered.

A phase with a `keep` list starts afresh: it keeps only the inherited entry kinds the list names,
and must lens or `drop` every inherited principle, so no principle reaches it still worded for another phase.

Every render, template, README.md and CONTRIBUTING.md is checked against the core's [style], and every
smell must point to a principle its skill has, before anything is written.

.claude-plugin/plugin.json is written too, because installs update only when its version changes.
"""

import json
import shutil
import tomllib
from pathlib import Path

here = Path(__file__).parent
LISTS = ("principle", "smell", "guard", "layer", "reference")
DOMAINS = ["core", *(path.stem for path in sorted((here / "profiles").glob("*.toml")))]


def read(path):
    return tomllib.loads(path.read_text())


def with_profile(base, profile, source):
    lenses = {lens.pop("principle"): lens for lens in profile.pop("lens", [])}
    unknown = lenses.keys() - {p["name"] for p in base["principle"]}
    if unknown:
        raise SystemExit(f"{source}: lens for a principle it does not inherit: {', '.join(sorted(unknown))}")
    restated = [
        {**p, **lenses[p["name"]], "base": p.get("base", p["statement"])} if p["name"] in lenses else p
        for p in base["principle"]
    ]
    added = {key: profile.pop(key, []) for key in LISTS}
    profile.pop("extends", None)
    return {
        **base,
        **profile,
        **{key: base[key] + added[key] for key in LISTS},
        "principle": restated + added["principle"],
        "sources": base["sources"] + [source],
    }


def domain_standard(name):
    if name == "core":
        return read(here / "principles.toml") | {"sources": ["principles.toml"]} | {"layer": [], "reference": []}
    profile = read(here / "profiles" / f"{name}.toml")
    return with_profile(domain_standard(profile.get("extends", "core")), profile, f"profiles/{name}.toml")


def phase_standard(phase_file, domain):
    phase = read(phase_file)
    source = f"phases/{phase_file.name}"
    base = domain_standard(domain)
    if "keep" in phase:
        keep = phase.pop("keep")
        dropped = set(phase.pop("drop", []))
        lensed = {lens["principle"] for lens in phase.get("lens", []) + phase[domain].get("lens", [])}
        unworded = [p["name"] for p in base["principle"] if p["name"] not in lensed | dropped]
        if unworded:
            raise SystemExit(f"{source} [{domain}]: lens or drop: {', '.join(unworded)}")
        base = base | {key: [] for key in LISTS if key not in keep and key != "principle"}
        base["principle"] = [p for p in base["principle"] if p["name"] not in dropped]
    domain_part = phase.pop(domain)
    for other in DOMAINS:
        phase.pop(other, None)
    standard = with_profile(base, phase, source)
    standard = with_profile(standard, domain_part, source)
    standard["sources"] = list(dict.fromkeys(standard["sources"]))
    standard["title"] = f"{standard['title']}: {standard['phase']}"
    standard["skill_name"] = "elegance-" + standard["phase"] + ("" if domain == "core" else f"-{domain}")
    return standard


def check_smells(standard):
    names = {p["name"] for p in standard["principle"]}
    stray = sorted({s["principle"] for s in standard["smell"]} - names)
    if stray:
        raise SystemExit(f"{standard['skill_name']}: smells point to missing principles: {', '.join(stray)}")


def check_style(text, style, source):
    text = text.lower()
    for phrase in style["allow"]:
        text = text.replace(phrase.lower(), "")
    found = sorted({word for word in style["british"] if word in text})
    if found:
        raise SystemExit(f"{source}: not {style['spelling']}: {', '.join(found)}")


def render_page(standard):
    page = (
        (here / "templates" / "page.html").read_text()
        .replace("__TITLE__", standard["title"])
        .replace("__SEARCH__", standard["search"])
        .replace("__ACCENT__", standard["accent"])
        .replace("__DATA__", json.dumps(standard).replace("</", "<\\/"))
    )
    return {f"pages/{standard['skill_name']}.html": page}


def render_skill(standard):
    """A lean SKILL.md, plus reference files an agent reads only when it needs them."""
    folder = f"skills/{standard['skill_name']}"
    examples = "".join(
        f"\n## {p['name']}\n\nBefore:\n\n```\n{p['before'].strip()}\n```\n\nAfter:\n\n```\n{p['after'].strip()}\n```\n"
        for p in standard["principle"]
    )
    files = {
        f"{folder}/references/examples.md":
            f"# Examples for {standard['skill_name']}\n\nOne before and after for each principle in SKILL.md.\n{examples}"
    }
    reading = ["- `references/examples.md`: a before and after for each principle. Read the one you need when a finding or recommendation would be clearer with a concrete change, or when you are unsure what a principle looks like in this kind of work."]
    if standard["reference"]:
        sources = "".join(f"- [{r['title']}]({r['url']})\n" for r in standard["reference"])
        files[f"{folder}/references/sources.md"] = f"# Sources for {standard['skill_name']}\n\n{sources}"
        reading.append("- `references/sources.md`: the official pages behind the platform guidance here. Read it when you cite a platform claim.")

    steps = "\n".join(f"{i}. {step}" for i, step in enumerate(standard["steps"], 1))
    principles = "\n\n".join(
        f"### {p['name']}\n{p['statement']} {p['why']}\n\nAsk: *{p['question']}*"
        for p in standard["principle"]
    )
    layers = "".join(
        f"### {layer['name']}\n{layer['holds']}\n\n" + "".join(f"- {rule}\n" for rule in layer["rules"]) + "\n"
        for layer in standard["layer"]
    )
    smells = "\n".join(
        f"- **{s['name']}**: {s['sign']}. ({s['principle']})" for s in standard["smell"]
    )
    guards = "\n".join(f"- {g['text']}" for g in standard["guard"])
    files[f"{folder}/SKILL.md"] = (here / "templates" / "skill.md").read_text().format_map({
        **standard,
        "sources": " + ".join(standard["sources"]),
        "steps": steps,
        "principles": principles,
        "layers": f"## Layers\n\n{layers}" if layers else "",
        "smells": smells,
        "guards": guards,
        "reading": "\n".join(reading),
        "frontmatter_name": json.dumps(standard["skill_name"]),
        "frontmatter_description": json.dumps(standard["skill_description"]),
    })
    return files


def render_entry(standards, version):
    """The skill that picks one of the others, so its list is always the skills rendered here."""
    skills = "\n".join(f"- `{s['skill_name']}`: {s['skill_description']}" for s in standards)
    entry = (here / "templates" / "entry.md").read_text()
    return {"skills/elegance/SKILL.md": entry.format(skills=skills, version=version)}


def render_plugin(core):
    plugin = {
        "name": "elegance",
        "version": core["version"],
        "description": "Skills that teach coding agents to write and review elegant work.",
        "author": {"name": "Gregory B. Chambers"},
        "homepage": "https://github.com/gregorybchambers/elegance",
    }
    return {".claude-plugin/plugin.json": json.dumps(plugin, indent=2) + "\n"}


standards = [
    phase_standard(phase_file, domain)
    for phase_file in sorted((here / "phases").glob("*.toml"))
    for domain in DOMAINS
    if domain in read(phase_file)
]
core = read(here / "principles.toml")
style = core["style"]
for path in (*sorted((here / "templates").iterdir()), here / "README.md", here / "CONTRIBUTING.md"):
    check_style(path.read_text(), style, path.relative_to(here))
for standard in standards:
    text = json.dumps({key: value for key, value in standard.items() if key != "style"})
    check_style(text, style, standard["skill_name"])
    check_smells(standard)

files = render_plugin(core) | render_entry(standards, core["version"])
for standard in standards:
    files |= render_page(standard) | render_skill(standard)

# Start empty, so a pairing removed from the source is removed here too.
for folder in ("skills", "pages"):
    shutil.rmtree(here / folder, ignore_errors=True)
for name, text in files.items():
    (here / name).parent.mkdir(parents=True, exist_ok=True)
    (here / name).write_text(text)
for standard in standards:
    print(f"rendered {standard['skill_name']}")
print("rendered elegance")
