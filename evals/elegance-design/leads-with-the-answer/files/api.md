# Bills service

`GET /bills` returns everything (see bills.json). Amounts are cents. Dates are the due date.

- `bills[]`: `id`, `name`, `category`, `due`, `cents`, `amount_is` (`exact` from a bill received, or `estimate` from past months), `autopay`, `status` (`unpaid`, `scheduled`, `paid`), `paid_on`, `account`. A negative amount is a credit.
- `accounts[]`: `id`, `name`, `balance_cents`, `as_of`, `sync` (`ok` or `failed`).
- `next_payday`: the date.

`POST /bills/<id>` with `{"status": "paid"}` or `{"status": "unpaid"}`. It only records what I did. It doesn't pay anything.
