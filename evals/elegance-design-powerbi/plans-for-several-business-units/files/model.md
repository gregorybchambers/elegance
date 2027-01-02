# Construction company model

Import model, refreshed daily at 5 AM. Four business units: Civil, Buildings, Mechanical and Electrical, and Concrete.

## Tables

- **Job** (one row per job): Job Key, Job Name, Business Unit Key, Customer Name, Customer Type (Outside or Business Unit), Contract Value, Bid Margin %, Status (Open or Complete)
- **Job Cost** (one row per job and month): Month, Job Key, Earned Revenue, Cost
- **Billing** (one row per invoice): Invoice Date, Job Key, Amount
- **Job Forecast** (one row per job and month): Month, Job Key, Expected Final Cost, Expected Final Revenue
- **Change Order**: Job Key, Submitted Date, Approved Date, Amount
- **Safety** (one row per business unit and month): Month, Business Unit Key, Hours Worked, Recordable Injuries
- **Plan** (one row per business unit and month): Month, Business Unit Key, Revenue Plan, Gross Margin Plan %
- **Financial Periods** (one row per month): Month, Status (Open or Closed), Closed On
- **Load Log** (one row per source table and load): Source Table, Loaded At, Data Through, Succeeded
- **Business Unit**, **Date**

## Measures

- `Total Earned Revenue = SUM('Job Cost'[Earned Revenue])`
- `Gross Margin %`, `Gross Margin Plan %`, `Revenue Plan`
- `Backlog` (contract value not yet earned, open jobs)
- `Billed To Date`, `Pending Change Orders`
- `Recordable Injury Rate` (per 200,000 hours)

## Notes

- Concrete does part of its work for Buildings and Civil. Those jobs have Customer Type = Business Unit.
- Buildings plans for a margin near 8% and Civil for one near 12%.
- `Revenue Plan` for the company already leaves out work between units.
