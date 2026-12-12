-- Grain: one row per order line. Tested unique on (order_id, line_number) in schema.yml.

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
