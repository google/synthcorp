# Head Office Consolidated Chain Sales Flash Reference (2026-08-07 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated sales combining company-store ZREL totals and franchise daily net sales received before cutoff. |
| ZREL Net Sales | Reconciled register-level net sales subtotal extracted from company-operated store Z-reports (`pos_z_reports`). |
| Flash Cutoff | Strict intake timestamp of `2026-08-07 16:00:00` for current-day flash consolidation. |
| Late Franchise Report | Any franchise submission timestamped strictly after 16:00:00; deferred to the subsequent cycle. |

## 2. Bespoke Metrics & Formulas

- **Company Store Net Sales** = SUM(`net_sales`) from `view_daily_sales_flash_summary_2026_08_07` across the 8 company-operated stores (`pos_s01`–`pos_s08`).
- **Franchise Flash Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `report_date = '2026-08-07'` AND `submitted_at <= '2026-08-07 16:00:00'`.
- **Consolidated Chain Net Sales** = `Company Store Net Sales` + `Franchise Flash Sales`.
- **Cutoff Compliance Threshold** = Submission timestamp must be `<= 16:00:00`; records where `submitted_at > '16:00:00'` fail inclusion and trigger roll-forward.

## 3. Status and Classification Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Company-store register batch reconciled for flash reporting. | Yes |
| `ON_TIME` | Franchise daily report submitted on or before 16:00:00. | Yes |
| `LATE` | Franchise daily report submitted past 16:00:00; rolled to next cycle. | No |
| `PENDING` | Franchise daily report unreceived at the 16:00:00 snapshot. | No |

## 4. Reporting Caveats

- `view_daily_sales_flash_summary_2026_08_07` contains exactly 8 rows corresponding to company stores `pos_s01` through `pos_s08`.
- The 72 historical rows in `franchise_daily_sales_reports` span `2026-08-01` through `2026-08-06`; zero franchise reports are in-hand for `2026-08-07` prior to 16:00.
- Regional breakdown must aggregate across exactly 3 regions (`North`, `South`, `Central`) spanning all 6 corporate districts.
- Franchise sales arriving past 16:00:00 must never be retroactively patched into the 16:00 flash table.