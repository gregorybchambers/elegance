# Examples for elegance-architecture

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
api-gateway -> visit-service -> message broker -> reminder-service
            -> patient-service -> cache
(one clinic, 40 visits a day, one developer)
```

After:

```
one web app: visits, reminders
one database
one daily run of reminders
```

## Measure what answers a question

Before:

```
Redis in front of the database, for performance.
```

After:

```
40 visits a day, page target under 2 s: one indexed query meets it.
No cache.
```

## Make modules deep

Before:

```
ReminderController -> ReminderService -> ReminderManager
  -> MessageProvider (interface, one implementation) -> SmsClient
```

After:

```
reminders.send_due(today) -> list[Failure]
hides: who is due, the wording, the SMS vendor, retries
```

## Keep concerns apart

Before:

```
POST /visits/cancel
  reads the row, checks the cutoff, updates it, sends the text, returns HTML
```

After:

```
can_cancel(visit, now) -> Allowed | TooLate      (plain values)
the route loads the visit, asks, saves, replies
```

## Make illegal states unrepresentable

Before:

```
if not visits.exists(room, start): visits.create(room, start)
```

After:

```
unique index on visits (room, start) where canceled_at is null
```

## Keep one source of truth

Before:

```
visits.patient_phone, reminders.phone and the records system's phone,
each edited separately
```

After:

```
Phone number: owned by the records system, read when a reminder is sent
```

## Keep behavior local

Before:

```
controllers/  services/  repositories/  mappers/
```

After:

```
visits/  reminders/
```

## Let names do the documenting

Before:

```
core-engine, data-manager, common-utils
```

After:

```
visits, reminders, records_import
```

## Grow from evidence

Before:

```
NotificationChannel plugins, so email and chat can be added later
```

After:

```
Reminders go by text message.
Left out: other channels. Add one when over 5% of texts fail (today 1%).
```

## Prefer plain to clever

Before:

```
Event sourcing, with a projection for each screen
```

After:

```
A visits table, with a canceled_at column
```
