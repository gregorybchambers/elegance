# Examples for elegance-requirements

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
- The app has a dark theme.
- The app has a manager dashboard.
- The app texts patients.
```

After:

```
| R2 | A patient can cancel or move a visit by replying to the reminder | G1 | ... |

Left out: dark theme. It affects neither missed visits nor phone time.
Bring back if front desk staff ask for it once the app is in use.
```

## Measure what answers a question

Before:

```
Goal: improve the booking experience.
Track: page views, logins, sessions.
```

After:

```
| G1. Patients keep or cancel their visits | Visits missed without notice, per month | 140 of 900 | 60 (proposed) |

Dr. Amari reviews it on the first Monday and adds or drops reminders.
```

## Keep concerns apart

Before:

```
R3. A nightly cron job sends reminders through Twilio.
```

After:

```
R3. Every patient with a visit tomorrow is reminded today.
```

## Make illegal states unrepresentable

Before:

```
Staff should be able to see cancellations easily.
```

After:

```
| # | Requirement | Serves | Done when |
| R4 | A canceled slot can be offered to someone else the same day | G1 | Canceling a test visit shows its slot as free within 5 minutes |
```

## Keep one source of truth

Before:

```
R8. Patients can cancel up to 2 hours before a visit.
(Billing asked for 24 hours.)
```

After:

```
| Question | Who decides | Until then |
| Is the cancellation cutoff 2 hours (front desk) or 24 (billing)? | Ines and Rob | Accept every cancellation, record the time |
```

## Let names do the documenting

Before:

```
Booking must be fast and user-friendly.
```

After:

```
A patient who has not used the page books a visit
in under two minutes without calling (proposed).
```

## Grow from evidence

Before:

```
R5. The app scores each patient's risk of missing a visit.
```

After:

```
98 of the 140 missed visits had a wrong phone number on file.
R1. Front desk staff confirm the phone number at every check-in.

Left out: risk scores. A reminder that never arrives fails at any score.
Bring back if misses stay above target once numbers are right.
```

## Prefer plain to clever

Before:

```
1. Executive summary   2. Personas   3. Functional requirements
4. Non-functional requirements   5. Assumptions   6. Glossary
```

After:

```
Problem · Goals · Requirements · Constraints · Left out · Open questions
```
