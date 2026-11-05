# Consolidated Chain Sales Flash Reference — 2026-08-23 16:00:00

Regional net sales aggregation covers company stores and franchise submissions across 3 regions (North, South, Central) and 6 districts.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company ZREL | Consolidated end-of-session net sales from company-operated register reports (`pos_z_reports`). |
| Franchise Flash | Daily net sales from `franchise_daily_sales_reports` received before the daily cutoff. |
| Cutoff Time | Strict operational deadline of 16:00:00 simulation time (`2026-08-23 16:00:00`). |
| Subsequent Cycle | The next reporting window where franchise reports received after 16:00:00 are recognized. |

## 2. Bespoke Metrics and Formulas

- **Company Region Net Sales** = SUM(`net_sales`) FROM `pos_z_reports` WHERE `report_type = 'ZREL'` GROUP BY `region_id`.
- **Franchise Hand Net Sales** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-23 16:00:00'`.
- **Chain Net Sales Flash** = Company Region Net Sales + Franchise Hand Net Sales.
- **Franchise Late Variance** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `submitted_at > '2026-08-23 16:00:00'`.

## 3. Status Encodings

| Stored value | Meaning | Included in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Final register Z-report for company store daypart. | Yes |
| `SUBMITTED` | Franchise report received at or before 16:00:00. | Yes |
| `LATE` | Franchise report arriving past 16:00:00; rolls to next cycle. | No |
| `MISSING` | No franchise report filed by cutoff; logged as zero in flash. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` contains 264 rows ($15,376.00 total, $58.24 average) across 12 franchisees through 2026-08-22; all 2026-08-23 franchise entries must be evaluated against the 16:00 cutoff.
- Company store rollups cover 26 physical locations in `stores` partitioned across the 3 target regions.
- Late submissions must not be purged or overwritten; they remain flagged as `LATE` to reconcile in the subsequent reporting cycle.
- Flash reporting reads only committed register summaries (`pos_z_reports`), ignoring unclosed intraday register tickets (`receipts`).