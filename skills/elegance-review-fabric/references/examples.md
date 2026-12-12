# Examples for elegance-review-fabric

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
// calculated column in the Direct Lake model
Sales[Profit] = Sales[Amount] - Sales[Cost]
```

After:

```
-- gold.fact_sales, computed once where it is testable
SELECT order_id, line_number, amount_usd, cost_usd,
       amount_usd - cost_usd AS profit_usd
FROM silver.order_lines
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
# pasted into six notebooks
def standardize_region(code):
    return {"N": "North", "S": "South", "E": "East", "W": "West"}.get(code, "Unknown")
```

After:

```
# a .whl installed in the team's Environment (Full mode for scheduled runs)
from sales_rules import standardize_region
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
Margin % = IFERROR(([Revenue] - [Cost]) / [Revenue], 0)
```

After:

```
CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS silver.orders
(CONSTRAINT non_negative CHECK (amount_usd >= 0) ON MISMATCH FAIL)
AS SELECT order_id, customer_id, amount_usd FROM bronze.orders;

Margin % = DIVIDE([Revenue] - [Cost], [Revenue])
```

## Keep one source of truth

Before:

```
Revenue LY = CALCULATE(SUM(Sales[Amount]), SAMEPERIODLASTYEAR('Date'[Date]))
Revenue YTD = CALCULATE(SUM(Sales[Amount]), DATESYTD('Date'[Date]))
```

After:

```
Revenue = SUM(Sales[Amount])
Revenue LY = CALCULATE([Revenue], SAMEPERIODLASTYEAR('Date'[Date]))
Revenue YTD = CALCULATE([Revenue], DATESYTD('Date'[Date]))
```

## Keep behavior local

Before:

```
%run ./config
orders = spark.table(f"{LAKEHOUSE}.orders")
```

After:

```
# parameters cell (Toggle parameter cell; pipelines override these)
run_date = "2026-12-01"

env = notebookutils.variableLibrary.getLibrary("sales_settings")
orders = spark.table(f"{env.silver_lakehouse}.orders")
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
West Revenue = CALCULATE([Revenue], FILTER(Sales, Sales[Region] = "West"))
```

After:

```
West Revenue = CALCULATE([Revenue], KEEPFILTERS(Sales[Region] = "West"))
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
daily.write.mode("overwrite").saveAsTable("gold.fact_sales")
```

After:

```
from delta.tables import DeltaTable

(DeltaTable.forName(spark, "gold.fact_sales").alias("t")
    .merge(daily.alias("s"), "t.order_id = s.order_id AND t.line_number = s.line_number")
    .whenMatchedUpdateAll()
    .whenNotMatchedInsertAll()
    .execute())
```

## Serve gold, not bronze

Before:

```
// Direct Lake table bound to bronze.raw_orders
Sales[Amount USD] = VALUE(Sales[amount]) / 100
```

After:

```
-- gold.fact_sales, read by the Direct Lake model
SELECT order_id, line_number, CAST(amount AS DECIMAL(18, 2)) / 100 AS amount_usd
FROM silver.order_lines
```

## Fail loudly, not slowly

Before:

```
Sales table    -> gold.vw_sales (a SQL view)
Security       -> row-level security on the SQL analytics endpoint
Behavior       -> Automatic (falls back silently)
```

After:

```
Sales table    -> gold.fact_sales (a Delta table)
Security       -> a model role on 'Region'
Behavior       -> Direct Lake on OneLake, or DirectLakeOnly
```
