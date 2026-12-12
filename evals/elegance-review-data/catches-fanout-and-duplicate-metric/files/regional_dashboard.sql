-- Regional revenue tile for the exec dashboard
SELECT region_name, month, SUM(amount_usd) AS revenue
FROM (
  SELECT r.region_name, DATE_TRUNC('MONTH', o.order_date) AS month, o.amount_usd, l.sku
  FROM main.silver.orders o
  JOIN main.silver.order_lines l ON l.order_id = o.order_id
  JOIN main.silver.customers c ON c.customer_id = o.customer_id
  JOIN main.silver.regions r ON r.region_id = c.region_id
  WHERE o.status IN ('complete', 'shipped')
) t
GROUP BY region_name, month
ORDER BY region_name, month
