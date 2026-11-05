# Consolidated Chain Sales Flash Reference (16:00 Cutoff)

Operational state as of 2026-08-18 16:00:00 across 3 regions (North, South, Central), 26 stores (including 8 company stores S01–S08 and 12 franchisees F01–F12), and 204 franchise daily sales records ($11,868.00 total).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined company-store ZREL sales and on-time franchise `net_sales`. |
| 16:00 Cutoff | Strict intake threshold; franchise submissions timestamped after 16:00:00 are excluded. |
| Company Store Subtotal | Summed register net sales across company stores S01–S08 via `pos_z_reports`. |
| Franchise Report | Daily sales record submitted per franchisee in `franchise_daily_sales_reports`. |

## 2. Metric Formulas and Thresholds

- **Company Store ZREL Net Sales** = `SUM(pos_z_reports.net_sales)` aggregated by `dim_region.region_name` for company-operated units; reads `net_sales` and `store_id`.
- **Franchise Flash Net Sales** = `SUM(franchise_daily_sales_reports.net_sales)` WHERE `submission_time <= '16:00:00'`; reads `net_sales` and `submission_time`.
- **Consolidated Chain Net Sales** = Company Store ZREL Net Sales + Franchise Flash Net Sales; evaluated daily at 16:00:00.
- **Late Franchise Exclusion Threshold** = Submissions where `submission_time > '16:00:00'`; flash net sales credited for current day is strictly $0.00.

## 3. Status and Transmission Encodings

| Stored value | Meaning | Included in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company store register reconciliation completed and released. | Yes |
| `ON_TIME` | Franchise report submitted at or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report received past 16:00:00; rolls to next reporting cycle. | No |
| `PENDING` | Awaiting register settlement or store transmission. | No |

## 4. Reporting Caveats

- Franchise reports submitted past 16:00:00 must not be backfilled into the current flash subtotal; they roll into the subsequent reporting cycle.
- The 204 ground-truth records in `franchise_daily_sales_reports` span 2026-08-01 through 2026-08-17 ($11,868.00 gross); 2026-08-18 reports received post-cutoff are excluded.
- Company store daily figures rely on 8 operating units (S01–S08) settling via `pos_z_reports`; missing terminal batches hold the affected store at pending.