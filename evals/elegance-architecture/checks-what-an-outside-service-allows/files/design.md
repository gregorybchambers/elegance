# Design: delivery rounds

One Django app on our existing server and PostgreSQL database. The kitchen uses it in a browser.

## Parts
| Part | Does | Interface | Hides | Serves |
|---|---|---|---|---|
| `members` | Keeps each member's address, coordinates and delivery days | `due(day)`, `change_address(member, address)` | How members are stored | R1, R2 |
| `places` | Turns an address into coordinates | `locate(address) -> Point or NotFound` | GeoFinder and its format | R1 |
| `rounds` | Splits a day's deliveries among the drivers by distance | `plan(day, drivers) -> list[Round]` | The splitting rule | R1 |
| Nightly run | At 2 a.m., calls `places.locate` for every member and saves the coordinates | One command, run by cron | The order of the steps | R2 |
| Kitchen pages | Today's rounds, members | Web pages behind the existing sign-in | Layout | R1, R2 |

## Data
| Fact | Home | Rule the schema enforces |
|---|---|---|
| Member's address and delivery days | `members` | Both required |
| Member's coordinates | `members`, kept for good and replaced by each nightly run | One pair per member |
| Round | `rounds`, worked out from the data when the page is opened | None stored |

## Outside systems
| System | What crosses | When it is late, wrong or down |
|---|---|---|
| GeoFinder, free plan | An address goes out, coordinates come back | The member keeps last night's coordinates. An address it cannot find is listed on the members page for the kitchen to correct. |

## Decisions
- One app, not services: one developer, one kitchen.
- A nightly run, not a lookup when the page opens: the kitchen prints rounds at 7 a.m. and should not wait.

## Left out
- Live traffic. Add it if drivers finish late more than once a week.

## Back to the PRD
None.
