# Consolidated Chain Sales Flash Reference (16:00 Cutoff)

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated net revenue combining company-operated store ZREL totals and franchise sales received prior to cutoff. |
| ZREL Net Sales | Register-closed net sales subtotal extracted from company store POS Z-reports. |
| Franchise Daily Report | Daily net sales record submitted per franchisee in `franchise_daily_sales_reports`. |
| Reporting Cycle | Daily flash reporting window ending strictly at 16:00:00. |

## Bespoke Metric Formulas

- **Company Regional Subtotal** = SUM(`net_sales`) from POS Z-reports filtered by region (North, South, Central) across 26 stores.
- **Eligible Franchise Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-19 16:00:00'`.
- **Chain Net Sales** = Regional Company Store ZREL Subtotals + Eligible Franchise Net Sales.
- **Late Franchise Exclusion Threshold** = Franchise submission timestamp > `16:00:00`; excluded from current flash and deferred to next cycle.

## Status Encodings

| Stored Value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Register closed and reconciled store sales report. | Yes |
| `ON_TIME` | Franchise report submitted on or before 16:00:00. | Yes |
| `LATE` | Franchise report submitted after 16:00:00 cutoff; deferred. | No |
| `PENDING` | Missing or unsubmitted report as of 16:00:00. | No |

## Reporting Caveats

- Chain Net Sales strictly reflects reports in hand by 16:00:00; franchise reports arriving past 16:00:00 are flagged as late and accounted for in the subsequent reporting cycle.
- The 216 historical rows in `franchise_daily_sales_reports` cover 12 franchisees across 2026-08-01 through 2026-08-18 totaling $12,560.00.
- Regional breakdown aggregates company stores across exactly 3 operational regions: North, South, and Central.
- Open register sessions lacking a generated Z-report prior to 16:00:00 do not emit a `ZREL` status and are excluded.