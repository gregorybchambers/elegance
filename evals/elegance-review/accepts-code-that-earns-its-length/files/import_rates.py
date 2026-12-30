"""Nightly import of the carrier's rate feed.

The carrier's export is assembled by hand, so a few bad rows are normal. Good rows are
loaded and bad ones are returned, because yesterday's rates are worse than a partial
update. The loader (load_rates.py) emails the bad rows, keeps yesterday's rates when no
row is good, and refuses an unknown zone or a repeated zone and weight.
"""

import csv
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass(frozen=True)
class Rate:
    zone: str
    max_kg: Decimal
    price: Decimal


@dataclass(frozen=True)
class RejectedRow:
    line: int
    reason: str


class BadRow(ValueError):
    pass


def positive_decimal(row: dict, column: str) -> Decimal:
    text = (row.get(column) or "").strip()
    try:
        number = Decimal(text)
    except InvalidOperation:
        raise BadRow(f"{column} is not a number: {text!r}")
    if not number.is_finite() or number <= 0:
        raise BadRow(f"{column} must be positive: {text!r}")
    return number


def parse_rate(row: dict) -> Rate:
    if None in row:  # DictReader stores fields beyond the header under None
        raise BadRow("too many columns")
    zone = (row.get("zone") or "").strip()
    if not zone:
        raise BadRow("zone is missing")
    return Rate(zone, positive_decimal(row, "max_kg"), positive_decimal(row, "price"))


def read_rates(feed) -> tuple[list[Rate], list[RejectedRow]]:
    # The feed never quotes a field. Read quotes as text, so a stray one cannot join lines.
    reader = csv.DictReader(feed, quoting=csv.QUOTE_NONE)
    rates = []
    rejected = []
    for row in reader:
        try:
            rates.append(parse_rate(row))
        except BadRow as problem:
            rejected.append(RejectedRow(reader.line_num, str(problem)))
    return rates, rejected
