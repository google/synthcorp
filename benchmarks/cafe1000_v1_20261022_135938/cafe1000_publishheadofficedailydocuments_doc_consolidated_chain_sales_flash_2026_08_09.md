# Head Office Consolidated Chain Sales Flash (16:00 Cutoff)

Operational reference for consolidating company-operated regional store totals and franchise daily net sales as of 2026-08-09 16:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated total combining company store ZREL net sales and timely franchise sales. |
| ZREL Net Sales | Register-closed net sales subtotal extracted from company POS terminal reconciliations. |
| Franchise Flash Report | Daily net sales submitted by any of the 12 franchisees (`fr_f01`–`fr_f12`) by 16:00. |
| Late Report | Franchise report submitted after 16:00:00; deferred to the next reporting cycle. |

## 2. Bespoke Metric Formulas and Thresholds

- **Company Regional Net Sales** = SUM(`net_sales`) grouped by `dim_region` across North, South, and Central regions for company stores (`pos_s01`–`pos_s08`) with status `ZREL`.
- **Franchise Qualified Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at` <= '2026-08-09 16:00:00'.
- **Chain Net Sales Flash** = Company Regional Net Sales + Franchise Qualified Net Sales.
- **Cutoff Threshold** = Exact timestamp `16:00:00`; submissions at `16:00:01` or later evaluate to late and fail inclusion.

## 3. Status Encodings

| Stored value | Meaning | Included in Flash |
| --- | --- | --- |
| `ZREL` | Company POS register report finalized and closed | Yes |
| `SUBMITTED` | Franchise daily report received on or before 16:00:00 | Yes |
| `LATE` | Franchise report submitted past the 16:00:00 cutoff | No |
| `MISSING` | No submission logged by cycle close | No |

## 4. Reporting Caveats

- As of 2026-08-09 16:00:00, `franchise_daily_sales_reports` holds 96 completed historical records ($5,536.00 total) across 12 franchisees from 2026-08-01 through 2026-08-08.
- Reports arriving after 16:00:00 are never backfilled into that day's flash subtotal; they are booked exclusively in the subsequent cycle.
- Company store subtotals must balance to the 8 active corporate units across the 3 designated regions.
- Voids and refunds (16 refund records totaling $72.00) are pre-deducted before POS `ZREL` generation.