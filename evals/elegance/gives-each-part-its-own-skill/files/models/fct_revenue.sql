-- dbt model
select distinct o.*, l.amount * l.qty as revenue
from {{ ref('orders') }} o join {{ ref('order_lines') }} l on l.order_id = o.id
where o.created_at >= current_date - 30
