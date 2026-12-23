# Design: laptop loan tool

Built by the two developers in team.md, for the PRD in prd.md.

## Parts
1. **API gateway** (Kong). Routes requests to the services below.
2. **Loan service** (Django, own PostgreSQL). Creates and closes loans. Before lending, it checks in Python that the laptop has no open loan. Stores the borrower's name, email and `is_leaver`.
3. **People service** (Django, own PostgreSQL). Stores employees with `last_day` and `status`. The desk can edit both.
4. **Leaver import**. Reads HR's nightly file from the shared folder, turns each row into a `Leaver`, and rejects and reports rows it cannot read. If no file has arrived by 6 a.m., it emails the desk.
5. **Reminder service** (Django). Listens for `loan.created` and `loan.returned` on Kafka and sends reminder emails through `NotificationChannelRegistry`, which has one channel, `EmailChannel`.
6. **Redis cache** in front of the loan list, for performance.
7. **Desk screens**. Late loans, lend and return, laptop history.

## Flow
The leaver import writes `last_day` to the people service, which publishes `person.leaving` on Kafka. The loan service hears it and sets `is_leaver`. The desk screens call the gateway, which calls the loan service.

## Sign-in
Company single sign-on, at the gateway and again in each service.
