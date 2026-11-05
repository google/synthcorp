# Head Office Consolidated Chain Sales Flash (16:00 Cutoff)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Flash Net Sales | Sum of released company store net sales and franchise sales received before cutoff. |
| 16:00 Cutoff | Hard threshold (16:00:00 simulation time) partitioning current flash from subsequent cycle. |
| Company Subtotal | Aggregated register ZREL net sales across North, South, and Central regions (stores S01–S08). |
| Late Report | Franchise filing timestamped after 16:00:00; deferred to the next reporting cycle. |

## 2. Metric Formulas and Thresholds

- **Company Net Sales** = SUM(`net_sales`) from POS register sessions where `status = 'ZREL'` grouped by `dim_region` (`North`, `South`, `Central`).
- **Franchise Flash Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` where `submission_time <= '16:00:00'` for `2026-08-14`.
- **Consolidated Chain Net Sales** = Company Net Sales + Franchise Flash Sales.
- **Late Exclusion Threshold** = Franchise report `submission_time > '16:00:00'`; excluded from current flash, deferred to next cycle.

## 3. Status Encodings

| Stored value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Register session closed, balanced, and released for company stores. | Yes |
| `SUBMITTED` | Franchise report received on or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report submitted past 16:00:00; held for subsequent cycle. | No |
| `MISSING` | No franchise report in hand by cutoff. | No |

## 4. Reporting Caveats

- Flash totals aggregate across 3 regions (`North`, `South`, `Central`) spanning 6 districts, 8 company stores, and 12 franchisees.
- `franchise_daily_sales_reports` contains 156 rows ($9,068.00 gross, $58.13 avg ticket) through 2026-08-13; same-day entries require strict timestamp validation.
- Franchise submissions past 16:00:00 must not be manually inserted into `view_daily_sales_flash_summary_2026_08_14`.
- Company stores operate across 18 registers (`registers` = 18); only closed sessions with `'ZREL'` status aggregate into flash totals.