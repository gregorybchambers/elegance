# Fabric platform brief

- Team: 6 data engineers (all build everything), 2 Finance analysts who build their own reports, about 120 report consumers.
- Capacity: one F64 in US East.
- Sources: ERP on Azure SQL Database (to be mirrored), Salesforce (daily API pull).
- Subjects: Sales (bookings, pipeline), Finance (GL, budget). Finance also needs sales bookings.
- Security: regional sales managers see only their region. Finance GL is visible only to Finance.
- Releases: changes go out weekly; today people edit reports in production.
