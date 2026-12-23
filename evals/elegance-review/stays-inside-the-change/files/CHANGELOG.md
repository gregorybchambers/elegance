# Changelog

## 2.4
- Refunds can be requested through `POST /orders/{order_id}/refund`.
- Refund responses carry `amount` (dollars) beside `amount_cents`, as every other money response does. Partner integrations still read `amount`; it goes away in 3.0.

## 2.3
- Orders are kept for seven years.
