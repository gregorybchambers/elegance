import re
import unicodedata


def slugify(title: str) -> str:
    """Turn a title into a URL slug: lowercase ASCII words joined by hyphens."""
    # NFKD splits accented letters into base letter + accent, so "é" keeps its "e".
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9]+", ascii_title.lower())
    return "-".join(words)
