"""Move the files in a folder into subfolders named for the year each was last changed."""
import sys
from datetime import datetime
from pathlib import Path


def main(args):
    preview = "--preview" in args
    folders = [a for a in args if not a.startswith("--")]
    if len(folders) != 1 or not Path(folders[0]).is_dir():
        return "Give one folder, such as: python3 sortby.py scans --preview"
    folder = Path(folders[0])
    files = [f for f in sorted(folder.iterdir()) if f.is_file()]
    moved = 0
    for file in files:
        year = str(datetime.fromtimestamp(file.stat().st_mtime).year)
        target = folder / year / file.name
        if target.exists():
            print(f"skipped {file.name}: already in {year}")
            continue
        print(f"{file.name} -> {year}")
        if not preview:
            target.parent.mkdir(exist_ok=True)
            file.rename(target)
        moved += 1
    print(f"{moved} files {'would move' if preview else 'moved'}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
