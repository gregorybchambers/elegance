"""Count the words in a plain text file and show the most common ones."""
import re
import sys
from collections import Counter
from pathlib import Path

SAMPLE = "The hall is open. The kettle is on. Come in."


def main(args):
    if len(args) != 1:
        return "Give one text file, such as: python3 tally.py story.txt\nOr try: python3 tally.py --sample"
    if args[0] == "--sample":
        text = SAMPLE
    else:
        path = Path(args[0])
        if not path.is_file():
            return f"No file called {path}. Check the name, and that you are in the right folder."
        text = path.read_text(encoding="utf-8-sig", errors="replace")
    words = re.findall(r"\w+(?:['’]\w+)*", text.lower())
    print(f"{len(words)} words, {len(set(words))} different")
    for word, count in Counter(words).most_common(10):
        print(f"{count:6}  {word}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
