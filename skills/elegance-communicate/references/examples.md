# Examples for elegance-communicate

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
[build][coverage][downloads][stars]
## Features
- Blazing fast, modular, extensible
## Project structure
src/ core/ utils/ ...
```

After:

```
Finds duplicate photos in a folder and lets you review them before
anything is deleted. For people with years of phone backups.
```

## Measure what answers a question

Before:

```
Blazing fast, even on large libraries.
```

After:

```
A scan of 10,000 photos took about 4 minutes on a 2023 laptop.
Leave it running; it resumes if you stop it.
```

## Make modules deep

Before:

```
## Installation
## Configuration (42 settings)
## Architecture
## Usage: see the wiki
```

After:

```
## Quick start
(four commands, ending in a list of duplicates from the sample photos)
## Step by step
All settings: docs/settings.md
```

## Keep concerns apart

Before:

```
2. Run `photosift scan`. This uses a perceptual hash, which we chose over
   SHA-256 because re-encoded images differ byte for byte, and ...
```

After:

```
2. Run `photosift scan ~/Pictures`.

(why it finds edited copies too: docs/matching.md)
```

## Make illegal states unrepresentable

Before:

```
photosift clean ~/Pictures
Note: this deletes files. Use --dry-run first.
```

After:

```
1. See what would go: `photosift clean ~/Pictures --dry-run`
2. This step deletes files. When the list looks right:
   `photosift clean ~/Pictures`
```

## Keep one source of truth

Before:

```
Results are saved to output/ by default.
(the code writes to ./photosift-report/)
```

After:

```
Results are saved to `photosift-report/`.
(copied from a run)
```

## Keep behavior local

Before:

```
Repeat the setup above with the flag from the options section.
```

After:

```
## Scan an external drive
1. Plug in the drive.
2. `photosift scan /Volumes/Backup --keep-cache`
**You should see:** `Scanned 8,120 photos, 312 duplicates`
```

## Let names do the documenting

Before:

```
## Snapshot restoration subsystem
```

After:

```
## Get deleted photos back
```

## Grow from evidence

Before:

```
Supports local folders, S3 (coming soon) and Google Photos (planned).
```

After:

```
Works on folders on your computer.
```

## Prefer plain to clever

Before:

```
Hydrate the venv, export your creds and invoke the CLI entrypoint.
```

After:

```
1. Install it: `pip install photosift`
2. Check that it works: `photosift --version`
```
