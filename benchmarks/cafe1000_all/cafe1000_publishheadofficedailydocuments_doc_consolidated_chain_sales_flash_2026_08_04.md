# Head Office Consolidated Chain Sales Flash Reference (2026-08-04 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Consolidated Chain Net Sales | Combined net sales of company stores and on-time franchise daily reports in hand as of 16:00. |
| ZREL Net Sales | Register-level closed net sales subtotal extracted from company store `pos_z_reports`. |
| 16:00 Cutoff | Daily reporting boundary (`2026-08-04 16:00:00`); determines inclusion in the flash subtotal. |
| Late Franchise Report | Any franchise submission timestamped after 16:00:00; rolled into the subsequent reporting cycle. |

## 2. Metric Formulas

- **Company Store Net Sales** = SUM(`net_sales`) from `pos_z_reports` grouped by `regions` (North, South, Central) across 8 company-operated units (`pos_s01`–`pos_s08`).
- **Franchise Flash Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE submission time ≤ `2026-08-04 16:00:00`.
- **Chain Net Sales Flash** = Company Store Net Sales + Franchise Flash Net Sales.
- **Late Submission Exclusion Threshold** = Franchise reports where submission time > `16:00:00` evaluate to excluded; count = 0 in current flash.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Flash |
| --- | --- | --- |
| `ZREL` | Finalized company store Z-report batch release. | Yes |
| `ON_TIME` | Franchise sales report submitted on or before 16:00 cutoff. | Yes |
| `LATE` | Franchise sales report submitted after 16:00 cutoff. | No |

## 4. Reporting Caveats

- Chain network covers 20 `stores` (8 company units, 12 `franchisees` across 6 `districts` and 3 `regions`).
- Historical `franchise_daily_sales_reports` contains 36 rows ($2,024.00, averaging $56.22) covering 2026-08-01 through 2026-08-03; 2026-08-04 submissions past 16:00 are excluded.
- Total `pos_z_reports` across company stores contains 49 rows ($20,349.58) across 2026-08-01 through 2026-08-03.
- Excluded late franchise submissions remain stored in `franchise_daily_sales_reports` and are reconciled in the next reporting cycle without restating the flash.