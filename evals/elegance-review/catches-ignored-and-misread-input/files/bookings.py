"""List or delete the room bookings that ended before a given day."""

import argparse
import sqlite3
import sys
from datetime import date, datetime


def parse_day(text: str) -> date:
    for pattern in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, pattern).date()
        except ValueError:
            continue
    sys.exit(f"Not a date: {text}")


def list_bookings(db, before: date, site: str | None) -> None:
    query = "SELECT site, room, ended_on FROM bookings WHERE ended_on < ?"
    values = [before.isoformat()]
    if site:
        query += " AND site = ?"
        values.append(site)
    for booking in db.execute(query, values):
        print(*booking)


def delete_bookings(db, before: date) -> None:
    where = "WHERE ended_on < ?"
    values = [before.isoformat()]
    count = db.execute(f"SELECT COUNT(*) FROM bookings {where}", values).fetchone()[0]
    if input(f"Delete {count} bookings for good? Type yes: ") != "yes":
        sys.exit("Stopped. Nothing was deleted.")
    with db:
        db.execute(f"DELETE FROM bookings {where}", values)
    print(f"Deleted {count} bookings.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["list", "delete"])
    parser.add_argument("--before", required=True, type=parse_day, help="a day, such as 2026-11-20")
    parser.add_argument("--site", help="only this site")
    args = parser.parse_args()

    db = sqlite3.connect("bookings.db")
    if args.action == "list":
        list_bookings(db, args.before, args.site)
    else:
        delete_bookings(db, args.before)


if __name__ == "__main__":
    main()
