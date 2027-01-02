# Examples for elegance-design-powerbi

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
6 cards, a map, a donut by channel, a gauge, a table of all orders
```

After:

```
Headline, revenue against target by month, gap to target by region
```

## Measure what answers a question

Before:

```
Text box: "Revenue fell 8% in the West"
```

After:

```
Headline =
VAR Gap = [Revenue] - [Revenue Target]
VAR Place = SELECTEDVALUE(Region[Region], "Selected regions")
RETURN
    SWITCH(
        TRUE(),
        ISBLANK([Revenue]), "No sales match these filters",
        ISBLANK([Revenue Target]), Place & ": no target set",
        Place & ": " & FORMAT(ABS(Gap), "$#,0") & IF(Gap < 0, " below", " above") & " target"
    )
```

## Make modules deep

Before:

```
A 14-column order table under the charts
```

After:

```
Subtitle on the region chart: "Right-click a region, then Drill through, for its orders"
Orders page: opens filtered, with a Back button
```

## Keep concerns apart

Before:

```
Page 1: Sales, stock and staffing overview
```

After:

```
Are we on target?  |  Which stores will run out this week?
```

## Make illegal states unrepresentable

Before:

```
Region: West, Year: 2021
(four blank visuals)
```

After:

```
No sales for West in 2021. Sales there start in 2023, so choose a later year.
```

## Keep one source of truth

Before:

```
Card: $4.2M    Gauge: $4.2M    Line chart, last point: $4.2M
```

After:

```
Line chart: revenue and target by month, last point labeled $4.2M against $4.6M
```

## Keep behavior local

Before:

```
Total revenue $4.2M
(filters pane hidden, West still selected from last week)
```

After:

```
West only. March is open: figures can still change.
Sales loaded Mar 10, 5:02 AM, through Mar 9. Excludes returns.
```

## Let names do the documenting

Before:

```
Sum of net_amt_usd by rgn_cd
```

After:

```
Which regions are furthest from target?   (US dollars)
```

## Grow from evidence

Before:

```
8 slicers, in case someone asks
```

After:

```
Month and Region: the two that readers ask about
```

## Prefer plain to clever

Before:

```
Donut with 9 slices in 9 colors
```

After:

```
Bars sorted by gap to target, gray, with those below target in the theme's alert color and labeled
```

## Start a conversation, not a verdict

Before:

```
Worst stores: 1. Harbor (J. Ruiz) -$14,200   2. Mill Road (T. Osei) -$9,800
```

After:

```
Where could a call help most?   (gaps not closing first)
Mill Road   $9,800 under target, wider than last week
            Fewer receipts than last month; spend per receipt is steady
            Ask: what changed in who comes in?
            Store's note: road closed until Mar 20. Agreed: review Mar 23
Harbor      $14,200 under target, gap closing for 3 weeks
            Ask: what is working?
```

## Delight without surprises

Before:

```
February margin 4.1%   (last month this page said 4.6%)
```

After:

```
February margin 4.1%, was 4.6% before late invoices. Closed Mar 8.
```
