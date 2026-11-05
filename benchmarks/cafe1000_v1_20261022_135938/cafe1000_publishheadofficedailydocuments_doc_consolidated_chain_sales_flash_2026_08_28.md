# Consolidated Chain Sales Flash Guide (2026-08-28 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Company-store POS register reconciliation release certifying finalized net sales. |
| Flash Subtotal | Aggregated regional sales compiled strictly from reports in hand by 16:00:00. |
| Late Report | Franchise daily sales report submitted past 16:00:00; rolled to the next cycle. |
| Chain Net Sales | Combined total of company store ZREL subtotals and on-time franchise submissions. |

## Metric Formulas and Thresholds

- **Company Regional Net Sales** = SUM(`net_sales`) FROM `pos_z_reports` WHERE `status = 'ZREL'`, aggregated across North, South, and Central regions in `dim_region`.
- **Franchise In-Hand Sales** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `submission_time <= '2026-08-28 16:00:00'`.
- **Consolidated Chain Net Sales** = Company Regional Net Sales + Franchise In-Hand Sales.
- **Late Cutoff Threshold** = Franchise report `submission_time > '2026-08-28 16:00:00'`; flagged as late and excluded from the day's flash.

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Register daily release reconciled; finalized company sales | Yes |
| `SUBMITTED` | Franchise daily report submitted at or before 16:00:00 | Yes |
| `LATE` | Franchise report submitted after 16:00:00; deferred to next cycle | No |
| `PENDING` | Report not yet received by head office | No |

## Reporting Caveats

- `franchise_daily_sales_reports` holds 324 rows ($18,732.00 gross amount, $57.81 average ticket) from 2026-08-01 to 2026-08-27 across 12 franchisees; 2026-08-28 records past 16:00 roll to the next cycle.
- Regional breakdown strictly maps all 26 stores to the 3 designated regions: North, South, and Central.
- Flash view `view_daily_sales_flash_summary_2026_08_28` contains 8 summary rows representing company store totals.
- Late franchise submissions cannot be retroactively injected into the 16:00 flash; they must be accounted for in the next reporting cycle.