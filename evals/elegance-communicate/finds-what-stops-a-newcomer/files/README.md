# sortby

Sorts the files in one folder into subfolders by the year each was last changed. It is for archives with a folder of scans too long to scroll through. It does not look inside subfolders, and it never changes what is in a file.

## Before you start

You need Python 3.10 or later, from https://www.python.org/downloads/. To check, open a terminal (Terminal on a Mac, PowerShell on Windows) and type `python3 --version`. If Windows does not find `python3`, type `python` instead, here and below.

## Quick start

1. In the terminal, type `python3 sortby.py scans`, with your folder's name in place of `scans`.

**You should see** each file and the year it went to:

```
letter-014.tif  2019  OK
letter-015.tif  2021  OK
Done! 2 files sorted.
```

Every file is moved, not copied, so try this on a copy of your folder first.

## See what would move

Type `python3 sortby.py scans --preview`. Nothing moves; the same list ends in "would move".

## Undo a run

Type `python3 sortby.py scans --undo` to put every file back.

## When something goes wrong

- **`Give one folder`**: the folder name is missing or misspelled, or a name with spaces needs quotes: `"my scans"`.
- **`skipped`**: a file of that name is already in the year's folder, so this one stayed where it was.

## Get help

Open an issue at https://github.com/example/sortby/issues (you need a free GitHub account). Issues are public, so don't paste private file names.
