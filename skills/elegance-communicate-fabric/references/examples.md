# Examples for elegance-communicate-fabric

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
## Revenue by month
[line chart]
## Revenue by region
[bar chart]
## Orders by channel
[bar chart]
```

After:

```
## West caused all of November's revenue drop
[bar chart: change in revenue by region, sorted]
So what: the West promotion ended Oct 31; renewing it is decision 1.
```

## Measure what answers a question

Before:

```
Active users: 18,204. Sessions per user: 3.1. Bounce rate: 41%.
```

After:

```
Decision 2 (extend the trial to 30 days) turns on one question:
do trial users convert later, or not at all?
32% of conversions arrive after day 14 (Jun to Nov).
```

## Make modules deep

Before:

```
# Q4 pipeline analysis
## Setup
## Data sources and method
## Exploratory charts
## Conclusions (cell 23)
```

After:

```
# Q4 pipeline: approve two hires by Jan 10 to hold the Q1 target
As of Dec 11. Pipeline coverage fell from 3.1x to 2.4x ...
| Decision | Options | Recommendation | Owner | Due | Status |
```

## Keep concerns apart

Before:

```
Churn rose because of the price change, so we should roll it back.
```

After:

```
Observed: monthly churn rose from 2.1% to 3.4% in the six weeks after the Oct 1 price change.
Inferred: the price change is the likeliest cause; no other change shipped then, but a seasonal dip is not ruled out.
Recommended: see decision 1.
```

## Make illegal states unrepresentable

Before:

```
We should probably decide soon whether to extend the promotion,
and someone needs to look at the West forecast.
```

After:

```
| Decision | Options | Recommendation | Owner | Due | Status |
| Extend West promotion | Extend to Jan 31; end now | Extend | Dana Ortiz | Dec 18 | Open |
| Re-forecast West Q1 | Re-forecast; keep plan | Re-forecast | Sam Lee | Jan 5 | Open |
```

## Keep one source of truth

Before:

```
df = spark.table("gold.fact_sales").toPandas()
revenue = df[df.status == "complete"].amount_usd.sum()
```

After:

```
import sempy.fabric as fabric

revenue = fabric.evaluate_measure(
    "Sales model", "Net Revenue",
    groupby_columns=["Region[Region]"],
    filters={"Date[Fiscal Quarter]": ["FY26 Q2"]})
```

## Keep behavior local

Before:

```
## Finding 3
As noted above (see the caveat in section 1), these figures exclude ...
```

After:

```
## Enterprise renewals are on track at 94%
Excludes the two accounts still in legal review (about 3% of value).
```

## Let names do the documenting

Before:

```
## Regional revenue
[chart: sum_amt_usd by rgn_cd]
```

After:

```
## West caused all of November's revenue drop
[chart: net revenue change by region]
```

## Grow from evidence

Before:

```
Recommendation: roll out the new onboarding flow to all regions.
(based on one region, three weeks)
```

After:

```
Recommendation: extend the onboarding test to two more regions for four weeks;
one region over three weeks is too little to call.
```

## Prefer plain to clever

Before:

```
[dual-axis chart: revenue (bars, left) and margin % (line, right)]
```

After:

```
[two small line charts, one above the other, sharing the month axis]
Margin held at 31% while revenue fell, so the drop is volume, not price.
```

## Declare the grain

Before:

```
Revenue: $4.2M
```

After:

```
Net revenue, completed orders, Nov 1 to 30: $4.2M (Sales model, Net Revenue)
```

## Make reruns safe

Before:

```
as_of = date.today()
```

After:

```
# parameters cell
as_of = "2026-12-11"
```

## Serve gold, not bronze

Before:

```
raw = spark.read.json("Files/raw/orders/")
clean = raw.dropDuplicates().filter("amount > 0")
```

After:

```
fabric.evaluate_measure("Sales model", "Net Revenue", ...)
```

## Fail loudly, not slowly

Before:

```
(end of notebook) Note: EMEA data for Dec 9 to 11 had not loaded.
```

After:

```
As of Dec 11. EMEA figures stop at Dec 8 (load delayed); EMEA totals
are about 10% low until the Dec 12 refresh.
```
