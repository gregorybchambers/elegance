# Design: laptop loan tool

One Django app on the existing virtual machine and PostgreSQL server, like our other three tools. The desk uses it in a browser. One cron run each morning at 6 reads HR's leaver file, reminds borrowers and emails the desk. Before launch, the desk enters the loans that are already out through the same lend page, with their real dates.

## Parts
| Part | Does | Interface | Hides | Serves |
|---|---|---|---|---|
| `loans` | Lends, takes back, closes a loan whose laptop is lost or that was entered by mistake, knows what is late and who had what | `lend(laptop, borrower, due, lent_on=today)`, `take_back(laptop, returned_on=today)`, `close(loan, reason, on=today)`, `late(today)`, `holders(laptop, date)` | The directory lookup, how history is kept | R2, R4, R5, C3 |
| `leavers` | Reads HR's file and finds open loans held by leavers | `import_file(path) -> Report`, `leaving_with_loans()` | HR's file format | R1, C4 |
| `reminders` | Sends each borrower the latest reminder that is due and not yet sent, until the loan is returned or closed | `send_due(today) -> Report` | Wording and timing | R3 |
| Morning run | Calls `leavers`, then `reminders`, then sends the desk one email: leavers with a loan, late loans, and anything that failed. A step that fails does not stop the next | One command, run by cron | The order of the steps | R1, R4 |
| Desk pages | Lend, return, late list, leaver list, history | Web pages behind company sign-on, open to the desk's directory group | Layout | R1, R2, R4, R5, C1 |

## Data
| Fact | Home | Rule the schema enforces |
|---|---|---|
| Laptop | `loans`. The 60 are entered once, a replacement is added the same way, and the desk picks from that list | Asset number is unique |
| Loan: laptop, dates, and the borrower's name, employee number and email | `loans`. The desk picks the borrower from the company directory and the three fields are copied on the day of the loan. For a loan already out to someone no longer in the directory, the desk types them | All required except `returned_on`, and the close date and reason, which are set together. An exclusion constraint on laptop and dates, so two loans of one laptop never overlap, except one closed as a mistake. The return day is not part of the loan, so a laptop can go out again the same day; `holders` counts that day for both borrowers. No return before its loan. A loan closed as lost still blocks lending that laptop and leaves the late list; one closed as a mistake is left out of `holders` |
| Last day of employment | HR's file. `leavers` keeps a read-only copy with the date of the file it came from, and keeps a row whose last day has passed until that person has no open loan | Employee number is unique |
| Reminder sent | `reminders` | One row per loan and scheduled reminder date, unique |

## Outside systems
| System | What crosses | When it is late, wrong or down |
|---|---|---|
| HR's file | Name, employee number, last day | No new file by 6 a.m.: yesterday's rows stay and the desk's email says so. A row that cannot be read is listed in the same email, and the other rows are used. |
| Mail server | Reminders and the desk's email | A failed reminder is not recorded as sent, so the next run sends it again. A crash between sending and recording can send one twice, which we accept. |
| Single sign-on and directory | Who is signed in, and the borrower's details | Nobody can sign in or lend, as with our other tools. The desk writes loans on paper and enters them afterwards. |

The desk's email goes out every morning, even with nothing to report. If it does not arrive, the run failed, and the desk calls us. The leaver and late lists on the pages are worked out from the data when opened, so they do not depend on email.

## Decisions
- One app, not services: two developers, about 25 loans a week, and nothing needs to be released separately.
- A morning cron run, not events: R1 allows one working day and HR sends one file a day.
- Loans are closed, never deleted, so the history in R5 is the loan table itself.

## Left out
- Cache. The largest list is 60 laptops. Add one if a page takes over 2 seconds.
- Other message channels. Add one when the PRD does.
- Deleting old loans. Waiting for Tom and Dana, so nothing is deleted. If they choose 12 months, the morning run deletes older loans, and R5 can then answer for the past year only.

## Back to the PRD
None beyond the retention question it already lists.
