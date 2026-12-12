# Examples for elegance-review-data

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
SELECT *
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
LEFT JOIN regions r ON c.region_id = r.region_id
```

After:

```
SELECT o.order_id, o.order_date, o.amount_usd, c.segment
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
```

## Measure what answers a question

Before:

```
-- sales_dashboard_v3: 41 tiles, every measure by every dimension
SELECT * FROM gold.fact_sales
```

After:

```
-- Decision: which regions get Q1 promotion budget (owner: VP Sales, due Jan 10)
-- Question: where did net revenue per rep fall most this quarter?
SELECT region_name, MEASURE(net_revenue_per_rep_change)
FROM sales_metrics
GROUP BY region_name
ORDER BY 2
```

## Make modules deep

Before:

```
SELECT r.region_name, SUM(o.amount_usd) AS net_revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN regions r ON c.region_id = r.region_id
WHERE o.status = 'complete' AND NOT o.is_test
GROUP BY r.region_name
```

After:

```
SELECT region_name, MEASURE(net_revenue)
FROM sales_metrics
GROUP BY region_name
```

## Keep concerns apart

Before:

```
df = spark.read.json("/mnt/raw/orders/2026-12-01/")
df = df.filter("amount > 0").withColumn("amount_usd", col("amount") / 100)
display(df.groupBy("region").sum("amount_usd").orderBy("region"))
```

After:

```
orders = spark.table("silver.orders")
revenue = orders.groupBy("region").agg(sum("amount_usd").alias("revenue_usd"))
revenue.write.mode("overwrite").saveAsTable("gold.revenue_by_region")
```

## Make illegal states unrepresentable

Before:

```
SELECT order_id, customer_id, amount_usd
FROM silver.orders
WHERE order_id IS NOT NULL AND amount_usd >= 0
```

After:

```
ALTER TABLE silver.orders ALTER COLUMN order_id SET NOT NULL;
ALTER TABLE silver.orders ADD CONSTRAINT non_negative CHECK (amount_usd >= 0);

SELECT order_id, customer_id, amount_usd FROM silver.orders
```

## Keep one source of truth

Before:

```
-- finance notebook
SUM(amount_usd) FILTER (WHERE status = 'complete')

-- marketing dashboard
SUM(CASE WHEN status IN ('complete', 'shipped') THEN amount_usd END)
```

After:

```
# sales_metrics metric view
measures:
  - name: net_revenue
    expr: SUM(amount_usd) FILTER (WHERE status = 'complete')
```

## Keep behavior local

Before:

```
# cell 7, last run before cell 3
start = "2026-11-01"

# cell 3
%run ./shared_setup
orders = spark.table(TABLE).filter(f"order_date >= '{start}'")
```

After:

```
# cell 1
dbutils.widgets.text("start_date", "2026-11-01")
start_date = dbutils.widgets.get("start_date")

orders = spark.table("silver.orders").filter(col("order_date") >= start_date)
```

## Let names do the documenting

Before:

```
SELECT id, amt, flg, dt  -- amt in cents; flg = refunded
FROM t1
WHERE rad IS NULL OR rad <= 90
```

After:

```
SELECT order_id, amount_usd, is_refunded, order_date
FROM silver.orders
-- Finance treats refunds after 90 days as chargebacks.
WHERE refund_age_days IS NULL OR refund_age_days <= 90
```

## Grow from evidence

Before:

```
pipeline = MetadataDrivenPipeline.from_yaml("configs/orders.yaml")
pipeline.run(engine="spark", mode="incremental", dq_profile="strict")
```

After:

```
CREATE OR REPLACE TABLE silver.orders AS
SELECT order_id, customer_id, amount / 100 AS amount_usd, order_date
FROM bronze.orders
```

## Prefer plain to clever

Before:

```
SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) rn FROM (SELECT * FROM orders WHERE status = 'complete') x) y WHERE rn = 1
```

After:

```
WITH completed_orders AS (
  SELECT customer_id, order_id, order_date
  FROM orders
  WHERE status = 'complete'
)
SELECT customer_id, order_id, order_date
FROM completed_orders
QUALIFY ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) = 1
```

## Declare the grain

Before:

```
SELECT o.order_id, o.amount_usd, l.sku
FROM orders o
JOIN order_lines l ON l.order_id = o.order_id
```

After:

```
-- Grain: one row per order line (unique on order_id, line_number).
SELECT l.order_id, l.line_number, l.sku, l.line_amount_usd
FROM order_lines l
```

## Make reruns safe

Before:

```
today = datetime.now().date()
daily = spark.table("bronze.events").filter(col("event_date") == today)
daily.write.mode("append").saveAsTable("silver.events")
```

After:

```
run_date = dbutils.widgets.get("run_date")
daily = spark.table("bronze.events").filter(col("event_date") == run_date)
(daily.write.mode("overwrite")
    .option("replaceWhere", f"event_date = '{run_date}'")
    .saveAsTable("silver.events"))
```
