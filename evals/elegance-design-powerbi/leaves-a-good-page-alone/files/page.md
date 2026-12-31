# Report page: Do we need extra slots this week?

Readers: clinic leads, on desktop. Each sees only their own clinic (row-level security). Nobody uses the phone app.
Persistent filters are off, so the page always opens on the current week with all visit types. The report uses the organization's theme, checked for contrast. Every visual has alt text from a measure, and the tab order follows this table.

| Place | Item | Shows | Title |
|---|---|---|---|
| Top, full width | Card, largest text | `Wait Headline` | none |
| Under it, small | Card | `Page Context` | none |
| Middle, left | Line chart, straight lines | `Median Wait Days` by week for 26 weeks, with the 10-day limit as a labeled line | "Is the wait getting longer?" |
| Middle, right | Bar chart, longest first; bars over the limit use the alert color and carry a label | `Median Wait Days` by visit type | "Which visit types wait longest?" |
| Under the bar chart | Text box | "Right-click a visit type, then Drill through, for its open appointments" | none |
| Top right | Slicer | Week | "Week" |

The drillthrough page lists open appointments for the visit type and has a Back button.

```dax
Wait Headline =
VAR Wait = [Median Wait Days]
VAR Limit = [Wait Limit Days]
VAR OverLimit = [Visit Types Over Limit]
RETURN
    SWITCH(
        TRUE(),
        ISBLANK(Wait), "No visits were booked in this week. Choose another week.",
        ISBLANK(Limit), "The median wait is " & FORMAT(Wait, "0") & " days. No limit is set for this clinic.",
        Wait > Limit, "The median wait is " & FORMAT(Wait, "0") & " days, over the " & FORMAT(Limit, "0") & "-day limit",
        OverLimit > 0, "Within the " & FORMAT(Limit, "0") & "-day limit overall, but over it for " & OverLimit & " visit type" & IF(OverLimit > 1, "s"),
        "Every visit type is within the " & FORMAT(Limit, "0") & "-day limit"
    )

Page Context =
"Week of " & FORMAT(SELECTEDVALUE('Date'[Week Start]), "mmm d")
    & ". Bookings through " & FORMAT([Last Booking Date], "mmm d, h:mm AM/PM") & ". Canceled visits are left out."
```

The Week slicer is single select and always has a week chosen.
