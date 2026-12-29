-- Grain: one row per order line, whatever the order's status.
-- schema.yml tests that (order_id, line_number) is unique and that every line's order is in stg_orders.

with lines as (
    select order_id, line_number, sku, quantity, unit_price_usd
    from {{ ref('stg_order_lines') }}
),

orders as (
    select order_id, customer_id, order_date, status
    from {{ ref('stg_orders') }}
)

select
    lines.order_id,
    lines.line_number,
    orders.customer_id,
    orders.order_date,
    orders.status,
    lines.sku,
    lines.quantity,
    lines.quantity * lines.unit_price_usd as line_amount_usd
from lines
join orders on orders.order_id = lines.order_id
