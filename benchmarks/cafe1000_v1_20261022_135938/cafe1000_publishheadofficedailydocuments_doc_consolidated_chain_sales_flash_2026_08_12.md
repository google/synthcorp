# Head Office Consolidated Chain Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Company-store Z-report net sales subtotal from POS register daily close. |
| Flash Cutoff | Strict 16:00:00 deadline; reports received after are flagged late and roll to the next cycle. |
| Company Store | Centrally operated store entity across North, South, or Central regions (20 stores total). |
| Franchise Report | Daily net sales record (`franchise_daily_sales_reports`) submitted across 12 franchisees. |

## Bespoke Metric Formulas

- **Chain Net Sales** = SUM company store ZREL net sales + SUM(`franchise_daily_sales_reports.net_sales`) WHERE `submission_time <= '2026-08-12 16:00:00'`.
- **Regional Flash Subtotal** = SUM(`net_sales`) grouped by `dim_region.region_name` across North, South, and Central (3 regions, 6 districts).
- **Excluded Late Sales** = SUM(`franchise_daily_sales_reports.net_sales`) WHERE `submission_time > '2026-08-12 16:00:00'`; deferred to subsequent reporting cycle.

## Status Code Encodings

| Stored value | Meaning | Counts toward 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Finalized POS company-store register reconciliation sales subtotal | Yes |
| `ON_TIME` | Franchise daily report submitted at or prior to 16:00:00 cutoff | Yes |
| `LATE` | Franchise report submitted past 16:00:00 cutoff; held for next cycle | No |
| `PENDING` | Unsubmitted franchise daily report | No |

## Reporting Caveats

- Franchise reports received past 16:00:00 are flagged `LATE`, excluded from the 2026-08-12 flash subtotal, and accounted for in the subsequent reporting cycle without retroactive restatements.
- `franchise_daily_sales_reports` contains 132 records ($7,656.00 gross, $58.00 average ticket) spanning 2026-08-01 through 2026-08-11.
- Regional breakdown consolidates across exactly 3 regions (`North`, `South`, `Central`) covering 20 stores and 6 districts.
- Do not combine unverified intra-day register sessions with closed `ZREL` batches when calculating company-store subtotals.