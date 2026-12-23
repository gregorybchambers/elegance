# PRD: loaner laptops come back

**Owner:** Priya Nair, IT operations · **Status:** Approved Jan 20, one question open · **Needed by:** March 1

## Problem
Last quarter 11 of our 60 loaner laptops never came back, at about $1,400 each. Nine were with people who had left the company: HR knew, and the help desk found out weeks later. The other two were late and the desk lost track. The five people on the desk spend about 6 hours a week chasing borrowers.

## Goals
| Goal | Measure | Today | Target |
|---|---|---|---|
| G1. Loaners come back | Laptops lost per quarter | 11 | 2 |
| G2. Less chasing | Desk hours per week spent chasing | 6 | 1 |

## Requirements
| # | Requirement | Serves | Done when |
|---|---|---|---|
| R1 | The desk is told when someone with a loan is leaving | G1 | A test leaver with an open loan reaches the desk within one working day of appearing in HR's file |
| R2 | The desk records each loan and return | G1, G2 | A laptop already on loan cannot be lent again until it is returned |
| R3 | Borrowers are reminded by email 2 days before a loan is due, then 3 days after the due date and every 3 days from there | G2 | Reminders go out with nobody on the desk acting, and stop when the return is recorded |
| R4 | The desk sees every late loan | G1 | A loan one day late is listed the next morning |
| R5 | The desk can show who had a laptop on any date | C3 | The desk answers "who had laptop 17 on Oct 3?" from the app |

## Constraints
- C1. Sign-in goes through the company single sign-on (security policy).
- C2. Live by March 1. Forty interns start March 8 and most need a loaner.
- C3. Finance must answer auditors who ask who held an item.
- C4. HR will send a file of leavers (name, employee number, last day) to a shared folder by 5 a.m. each day. It lists everyone, interns included, whose last day is in the next 30 days or the past 90. HR offers nothing else.

## Left out
- A public API for other systems. Bring back when a named partner asks.
- Slack messages. Bring back if borrowers ignore email.
- Predicting late returns. Bring back if late returns become the larger share of losses.

## Open questions
| Question | Who decides | Until then |
|---|---|---|
| Delete loan records after 12 months (security) or keep them three years (finance)? | Tom Reyes and Dana Whitfield | Delete nothing |
