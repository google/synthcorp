# Head Office Consolidated Chain Sales Flash Reference (2026-08-01 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated net sales combining company stores and on-time franchise submissions. |
| Company Flash | Aggregated ZREL net sales from 8 company-operated stores across North, South, and Central regions. |
| Franchise Cutoff | Strict operational deadline of 16:00:00; submissions past this time are excluded. |
| ZREL | POS status indicating Z-Report register settlement release has occurred. |

## 2. Bespoke Metrics & Thresholds

- **Company Store Net Sales** = `SUM(daily_sales_summary.net_sales)` aggregated across North, South, and Central regions where status is `ZREL`.
- **Franchise Flash Net Sales** = `SUM(net_sales)` from franchise reports where `submission_time <= '2026-08-01 16:00:00'`; submissions past cutoff yield 0.
- **Consolidated Chain Net Sales** = Company Store Net Sales + Franchise Flash Net Sales as of the 16:00:00 cutoff.
- **Late Franchise Exclusion Threshold** = Franchise submission timestamp `> '2026-08-01 16:00:00'`; excludes report from current flash and defers to next cycle.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Z-Report Released: company store daily register settlement released. | Yes |
| `OPEN` | Register session or batch still active without released Z-report. | No |
| `ON_TIME` | Franchise report submitted on or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report submitted after 16:00:00 cutoff; rolls to subsequent cycle. | No |

## 4. Reporting Caveats

- All 12 franchisee daily sales tables (`fr_f01_daily_sales` through `fr_f12_daily_sales`) have 0 rows submitted as of 16:00:00, contributing $0.00 to franchise flash sales.
- Company-store flash aggregation covers 8 company stores tracked across 3 regions and 6 districts, reflected in `daily_sales_summary` (8 rows) and `view_daily_sales_flash_summary_2026_08_01` (8 rows).
- Company POS registers record 793 receipts ($7,389.32 gross revenue) across 18 register sessions and 18 register reconciliations.
- Reports flagged `LATE` must not be manually forced into the 16:00:00 flash subtotal under any condition.