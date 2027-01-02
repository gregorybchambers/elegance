# Store sales model

Import model, refreshed daily at 5 AM. Fiscal months match calendar months.

## Tables

- **Sales** (one row per receipt line): Receipt No, Date, StoreKey, ProductKey, Quantity, Net Amount (US dollars, returns already taken out)
- **Targets** (one row per store and month): Month, StoreKey, Target Amount. Stores in their first three months have no target.
- **Store** (61 rows): StoreKey, Store Name, Region (North, South, East, West), City, Manager Name, Open Date
- **Product**: ProductKey, Product Name, Category (9 values)
- **Date**: Date, Month, Year, marked as the date table

Sales and Targets both relate to Store and Date.

## Measures

- `Net Sales = SUM(Sales[Net Amount])`
- `Sales Target = SUM(Targets[Target Amount])`
- `Units = SUM(Sales[Quantity])`
- `Receipts = DISTINCTCOUNT(Sales[Receipt No])`
- `Last Sale Date = MAX(Sales[Date])`

## Security

Each regional manager has a role that shows only the stores in their region.
