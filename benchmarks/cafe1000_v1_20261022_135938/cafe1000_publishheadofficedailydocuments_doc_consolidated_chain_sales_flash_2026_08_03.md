# Head Office Consolidated Chain Sales Flash Reference (2026-08-03 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled register net sales from company-operated store Z-reports (`pos_z_reports`). |
| Franchise Daily Net Sales | Self-reported daily net sales submitted in `franchise_daily_sales_reports`. |
| 16:00 Cutoff | Deadline for intraday intake; records received after 16:00:00 roll over to next reporting cycle. |
| Consolidated Chain Net Sales | Combined sum of regional company ZREL subtotals and timely franchise daily net sales. |

## 2. Metric Formulas and Thresholds

- **Company Store ZREL Net Sales** = `SUM(pos_z_reports.gross_amount - pos_discounts_raw.discount_amount)` grouped by `regions` (North, South, Central) for company stores (`stores` 1–8).
- **Intraday Franchise Net Sales** = `SUM(franchise_daily_sales_reports.net_sales)` WHERE `submission_time <= '2026-08-03 16:00:00'`.
- **Consolidated Chain Net Sales** = Regional Company ZREL Subtotals + Intraday Franchise Net Sales.
- **Cutoff Variance Threshold** = Franchise reports missing by 16:00:00 are flagged as late, excluded from the flash, and held for the subsequent cycle.

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Reconciled company-store daily register report. | Yes |
| `ON_TIME` | Franchise report submitted at or before 16:00:00. | Yes |
| `LATE` | Franchise report submitted past 16:00:00; excluded until next cycle. | No |
| `PENDING` | Awaiting franchise report as of 16:00:00 cutoff. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` contains 24 rows ($1,300.00 gross, $54.17 average) spanning 2026-08-01 through 2026-08-02 across 12 `franchisees`; post-16:00 submissions for 2026-08-03 are excluded.
- Company chain aggregation spans 3 `regions` and 6 `districts` across 8 company-operated units (`pos_s01`–`pos_s08`).
- `pos_z_reports` tracks 31 completed reports through 2026-08-02; intra-day company-store flash figures read from active register sessions.
- Excluded late franchise submissions must not be back-dated into the closed 16:00 flash table.