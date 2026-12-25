Regional Sales report, handover notes (Lena, BI team, 2026-12-18)

- report "Regional Sales", in the "Sales Insights" app. audience: about 40 regional sales managers, not technical, most open it on a laptop Monday morning before their team call
- Direct Lake semantic model "Sales model" over gold.fact_sales, gold.dim_region. pipeline pl_sales_nightly loads bronze->silver->gold, finishes ~5:30 AM ET every day
- pages: Overview (net revenue vs target, by region), Accounts (table of accounts, sortable), Trend (13 months)
- Region slicer top left on every page, Month slicer next to it. people forget the slicer keeps its last setting, "Reset filters" button top right clears both
- RLS: role RegionManager filters dim_region by user email. a manager only sees own region, so their total never matches the company number the VP quotes. top question we get
- measures: Net Revenue = CALCULATE(SUM(fact_sales[amount_usd]), fact_sales[status]="complete") - [Returns]. Target Attainment % = DIVIDE([Net Revenue],[Target])
- second top question: CRM shows a bigger number. CRM counts orders when signed, we count when completed, less returns
- returns land up to 5 days late, so the last 5 days of net revenue read high and then come down
- export: on Accounts, hover the table, More options (...), Export data
- commission is NOT calculated from this report, finance does that separately, people keep trying
- support contact: need to decide, was me but I'm moving teams
- access requests: not sure who approves now
