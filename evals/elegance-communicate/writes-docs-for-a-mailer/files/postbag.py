"""Send one personal email to each person in a CSV file."""
import argparse
import csv
import datetime as dt
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

DAILY_LIMIT = 200  # most small mail plans block an account that sends more
OUTBOX = Path("postbag-outbox")
LOG = OUTBOX / "sent.csv"

SAMPLE_PEOPLE = "name,email\nAda,ada@example.org\nBashir,bashir@example.org\nChidi,chidi@example.org\n"
SAMPLE_LETTER = "Subject: Hello {name}\n\nDear {name},\n\nThe hall is open again from Monday.\n"


def load_people(path):
    with open(path, newline="", encoding="utf-8") as f:
        people = list(csv.DictReader(f))
    if not people or "email" not in people[0]:
        sys.exit(f"{path}: needs a header row with an 'email' column")
    return people


def fill(letter, person):
    try:
        text = letter.format(**person)
    except KeyError as missing:
        sys.exit(f"The letter uses {{{missing.args[0]}}}, but the people file has no such column")
    first, _, body = text.partition("\n")
    if not first.startswith("Subject: "):
        sys.exit("The letter's first line must start with 'Subject: '")
    message = EmailMessage()
    message["Subject"], message["To"] = first.removeprefix("Subject: "), person["email"]
    message.set_content(body.strip())
    return message


def sent_log():
    if not LOG.exists():
        return []
    with open(LOG, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def preview(messages):
    OUTBOX.mkdir(exist_ok=True)
    for n, message in enumerate(messages, 1):
        (OUTBOX / f"{n:03}.txt").write_text(f"To: {message['To']}\nSubject: {message['Subject']}\n\n{message.get_content()}")
    print(f"Wrote {len(messages)} previews to {OUTBOX}/. Nothing was sent.")


def send(messages, yes):
    host, user, password = (os.environ.get(k) for k in ("POSTBAG_HOST", "POSTBAG_USER", "POSTBAG_PASSWORD"))
    if not (host and user and password):
        sys.exit("Set POSTBAG_HOST, POSTBAG_USER and POSTBAG_PASSWORD first")
    log = sent_log()
    done = {row["email"] for row in log}
    today = dt.date.today().isoformat()
    room = DAILY_LIMIT - sum(row["date"] == today for row in log)
    todo = [m for m in messages if m["To"] not in done]
    print(f"{len(messages) - len(todo)} already sent, {len(todo)} to go, room for {room} today.")
    if not yes and input(f"Send {min(room, len(todo))} emails now? Type yes: ") != "yes":
        sys.exit("Stopped. Nothing was sent.")
    OUTBOX.mkdir(exist_ok=True)
    with smtplib.SMTP_SSL(host) as smtp, open(LOG, "a", newline="", encoding="utf-8") as f:
        smtp.login(user, password)
        writer = csv.writer(f)
        if not log:
            writer.writerow(["email", "date"])
        for message in todo[:room]:
            message["From"] = user
            smtp.send_message(message)
            writer.writerow([message["To"], today])
            f.flush()
    left = len(todo) - len(todo[:room])
    print(f"Daily limit reached: {left} left. Run the same command tomorrow." if left else "All sent.")


def main():
    ap = argparse.ArgumentParser(prog="postbag", description=__doc__)
    ap.add_argument("people", nargs="?", help="CSV file with an email column")
    ap.add_argument("letter", nargs="?", help="text file; the first line is the subject")
    ap.add_argument("--sample", action="store_true", help="use three made-up people and a made-up letter; never sends")
    ap.add_argument("--send", action="store_true", help="really send (without it, only previews are written)")
    ap.add_argument("--yes", action="store_true", help="do not ask before sending")
    args = ap.parse_args()
    if args.sample:
        people = list(csv.DictReader(SAMPLE_PEOPLE.splitlines()))
        return preview([fill(SAMPLE_LETTER, p) for p in people])
    if not (args.people and args.letter):
        ap.error("give a people file and a letter file, or try --sample")
    people = load_people(args.people)
    messages = [fill(Path(args.letter).read_text(encoding="utf-8"), p) for p in people]
    send(messages, args.yes) if args.send else preview(messages)


if __name__ == "__main__":
    main()
