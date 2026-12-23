# PRD: self-serve report exports

**Owner:** Lena Ortiz · **Status:** Draft · **Target:** April 15

## Problem
Customers cannot export their own reports, so they email support. In November support handled 310 export requests, and each took about 12 minutes. The median customer waited 9 hours for the file.

## Goals
- G1. Cut export requests to support from 310 a month to under 30 by the end of June.
- G2. Make customers more engaged with reporting.

## Requirements
- R1. (G1) A customer can export any report they can view as CSV, and gets the file within 2 minutes for exports of up to 50,000 rows.
- R2. (G1) An export contains every row that matches the report's current filters, and no row the customer lacks permission to view.
- R3. (G1) Export files are cached in Redis with a 24-hour expiry.
- R4. (G1) When an export fails, the customer sees why and can try again without contacting support.
- R5. The reporting pages support a dark theme.
- R6. (G1) The export screen is intuitive.
- R7. Sign-in goes through Okta. This is company policy (security review SR-88).

## Limits
- One export holds at most 10,000 rows. Above that, the customer is told the limit before the export starts and can narrow the report.

## Measures
- Export requests to support per month (G1), reviewed by Lena on the first Monday.
- Share of exports delivered within 2 minutes (G1), reviewed by Lena on the first Monday.
- Total page views on reporting pages.

## Out of scope
- Scheduled exports. Bring back if more than 20 customers a month ask for them.
- Excel format. CSV opens in Excel, and no customer in the November requests asked for anything else.

