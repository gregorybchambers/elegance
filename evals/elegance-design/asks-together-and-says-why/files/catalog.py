"""The public seed catalog. One search takes a second or two, and it allows about 20 a minute."""
import time
from dataclasses import dataclass


@dataclass
class Entry:
    id: str
    name: str
    maker: str
    kind: str      # tomato, bean, ...
    page: str      # its page on the web
    score: float   # 0 to 1, how well the name fits the search


class Busy(Exception):
    """Too many searches. Wait `seconds`, then try again."""
    def __init__(self, seconds):
        super().__init__(f"429 retry after {seconds}")
        self.seconds = seconds


_calls = 0
_DATA = None


def search(name: str, maker: str = "") -> list[Entry]:
    """Up to 3 entries, best first. Can be empty. Raises Busy, or OSError with no connection."""
    global _calls
    _calls += 1
    time.sleep(1.3)
    if _calls % 11 == 0:
        raise Busy(25)
    base = name.lower().strip()
    if "mystery" in base:
        return []
    def e(n, title, m, score):
        return Entry(f"{abs(hash_(title + m)) % 90000 + 10000}", title, m, "vegetable", f"https://seeds.example/{hash_(title + m) % 90000 + 10000}", score)
    if "?" in name or "(" in name:
        clean = name.replace("?", "").split("(")[0].strip()
        return [e(1, clean + " Improved", maker or "Oakhollow", 0.78), e(2, clean, "Reedmere", 0.74), e(3, clean + " Dwarf", "Oakhollow", 0.51)]
    return [e(1, name, maker or "Oakhollow", 0.99)]


def hash_(text):
    value = 7
    for ch in text:
        value = (value * 31 + ord(ch)) % 1000003
    return value
