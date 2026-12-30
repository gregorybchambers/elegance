"""Turn a library catalog export into a shelf list sorted by author."""
import argparse
import csv
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

CATALOG = "https://books.example.org/search?"
OUTPUT = Path("shelflist.txt")


def load_books(path):
    if not path.is_file():
        sys.exit(f"No file called {path}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if "Title" not in (reader.fieldnames or []):
            sys.exit("This file has no Title column")
        return [{"title": row["Title"], "author": row.get("Author") or ""} for row in reader]


def look_up_author(title):
    query = urllib.parse.urlencode({"title": title})
    with urllib.request.urlopen(CATALOG + query, timeout=10) as reply:
        return json.load(reply).get("author", "")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("export", type=Path, help="CSV file exported from the catalog")
    ap.add_argument("--by-title", action="store_true", help="sort by title instead of author")
    ap.add_argument("--lookup", action="store_true", help="find missing authors in the books.example.org catalog")
    args = ap.parse_args()

    books = load_books(args.export)
    if args.lookup:
        for book in books:
            if not book["author"]:
                book["author"] = look_up_author(book["title"])
    if args.by_title:
        books.sort(key=lambda book: book["title"])
    else:
        books.sort(key=lambda book: (not book["author"], book["author"], book["title"]))

    lines = [f"{book['author'] or '(no author)'}: {book['title']}" for book in books]
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(books)} books listed in {OUTPUT}")
    missing = sum(not book["author"] for book in books)
    if missing:
        print(f"{missing} {'has' if missing == 1 else 'have'} no author and {'is' if missing == 1 else 'are'} at the end")


if __name__ == "__main__":
    main()
