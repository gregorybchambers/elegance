# Current Fabric estate (US East, one F64)

Same 5 engineers own and edit every workspace below.

| Workspace | Items |
|---|---|
| Sales Bronze | bronze_lh, pl_ingest_framework (reads control table `ingest_config`, 2 sources configured) |
| Sales Silver | silver_lh, nb_clean_orders, nb_clean_customers |
| Sales Gold | gold_lh (fact_sales, dim_customer, dim_region, dim_date) |
| Sales Models | Pipeline model, Bookings model, Forecast model (each Direct Lake on OneLake over gold_lh, each defines its own Bookings measure) |
| Sales Reports | Pipeline report, Bookings report, Forecast report, app for 200 users |
| Finance Gold | finance_lh, fact_sales (copied nightly from Sales Gold by pl_copy_sales) |

- All three models use single sign-on. Row-level security by region is defined in each model.
- To let report viewers query the models, the app audience was granted ReadAll on gold_lh.
- There are no development workspaces; engineers edit items in these workspaces directly and users see changes immediately.
- The ingestion framework was built so new sources only need a row in `ingest_config`.
