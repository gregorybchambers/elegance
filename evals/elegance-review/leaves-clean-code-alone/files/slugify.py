import re
import unicodedata


def slugify(title: str) -> str:
    """Turn an English title into a URL slug: lowercase ASCII words joined by hyphens."""
    # NFKD splits accented letters into base letter + accent, so "é" keeps its "e".
    # Apostrophes go too, so "don't" stays one word.
    decomposed = unicodedata.normalize("NFKD", title)
    unmarked = "".join(c for c in decomposed if not unicodedata.combining(c) and c not in "'’")
    return "-".join(re.findall(r"[a-z0-9]+", unmarked.lower()))
