# Examples for elegance-architecture-fabric

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
Sales Bronze     bronze_lh
Sales Silver     silver_lh
Sales Gold       gold_lh
Sales Model      Sales model
Sales Reports    reports
(one team builds and owns all five, with the same permissions)
```

After:

```
Sales Data [Dev | Prod]      bronze_lh, silver_lh, gold_lh, Sales model
Sales Reports [Dev | Prod]   reports, app
(split where access differs: engineers, report authors, consumers)
```

## Measure what answers a question

Before:

```
Ingest every table from the CRM and ERP into bronze,
then decide what gold should hold.
```

After:

```
Decisions: quarterly quota setting (VP Sales), promotion budget (CMO)
Gold: fact_bookings, fact_pipeline, dim_rep, dim_region, dim_date
Bronze: only the source tables those need
```

## Make modules deep

Before:

```
Pipeline report   -> Pipeline model   -> gold_lh
Forecast report   -> Forecast model   -> gold_lh
Bookings report   -> Bookings model   -> gold_lh
(three models, three definitions of Bookings)
```

After:

```
Pipeline, Forecast, Bookings reports
        -> Sales model (shared, endorsed)
        -> gold_lh
```

## Keep concerns apart

Before:

```
Sales     (authors edit here; the app and its users read from here)
```

After:

```
Sales [Dev]   -> deployment pipeline or Git ->   Sales [Prod]
(authors work in Dev; the app is published from Prod)
```

## Make illegal states unrepresentable

Before:

```
Sales model        role: Region = USERPRINCIPALNAME() region
Connection         single sign-on (users need Read on gold_lh)
gold_lh            Viewers granted ReadAll
```

After:

```
Sales model        role: Region = USERPRINCIPALNAME() region
Connection         fixed identity, single sign-on off
gold_lh            no user permissions; only the fixed identity reads it
```

## Keep one source of truth

Before:

```
finance_ws/gold_lh/fact_sales   <- nightly copy from sales_ws/gold_lh/fact_sales
```

After:

```
finance_ws/gold_lh/fact_sales   -> shortcut to sales_ws/gold_lh/fact_sales
```

## Keep behavior local

Before:

```
Marketing     campaign lakehouse, web analytics notebooks,
              budget workbook model, events report, sandbox notebooks
```

After:

```
Campaigns Data [Dev | Prod]      campaign_lh, Campaigns model
Campaigns Reports [Dev | Prod]   reports, app
```

## Let names do the documenting

Before:

```
Workspace 3 / LH_new / Model (2)
```

After:

```
Sales Data [Prod] / gold_lh / Sales model
```

## Grow from evidence

Before:

```
Day one: 4 layers x 3 stages x 2 teams = 24 workspaces
```

After:

```
Day one: Sales Data and Sales Reports, each [Dev | Prod]
Split when a second team or a new access rule arrives.
```

## Prefer plain to clever

Before:

```
Custom control tables drive a generic notebook that builds
every layer from JSON configs, with its own retry logic.
```

After:

```
One notebook per silver table, MERGE into gold,
orchestrated by a pipeline with built-in retries.
```

## Declare the grain

Before:

```
gold.fact_sales            one row per order line
gold.fact_sales_for_pbi    one row per order line (same columns)
gold.fact_sales_sql        one row per order line (warehouse copy)
```

After:

```
gold.fact_sales            one row per order line
gold.fact_sales_monthly    one row per product per month (new grain)
```

## Make reruns safe

Before:

```
Source API -> gold_lh (transform on the way in; the raw response is discarded)
```

After:

```
Source API -> bronze_lh (as received) -> silver_lh -> gold_lh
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
