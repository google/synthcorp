# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Terminal net revenue extracted from finalized Z-reports (`pos_z_reports` / `view_daily_sales_flash_summary_*`). |
| Daily Sales Flash | Daily revenue snapshot covering stores 1 through 8 prior to weekly accounting consolidations. |
| Void Count | Total cancelled transactions logged in `receipt_voids` (106 total system rows) or `pos_voids_raw` (85 rows). |
| Register Reconciliation | Balancing session verifying physical drawer cash against tender settlements across 126 register sessions. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` for released terminal batches; Store 1 records $1,197.95 and all 8 stores total $7,247.46 in the daily flash.
- **Void Count** = COUNT(`void_id`) from `receipt_voids`; the current daily flash reports 0 voids for store IDs 1 through 8.
- **Drawer Variance Threshold** = ABS(`drawer_actual_cash` − `expected_cash`) from `register_reconciliations`; discrepancies greater than $10.00 require audit review.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released: terminal end-of-day audit finalized and posted. | Yes |
| `OPEN` | Active register session in `register_sessions` prior to closeout. | No |
| `VOID` | Cancelled receipt line or aborted transaction in `receipt_voids`. | No |

## Reporting Caveats

- Store 1 (s01) totals $1,197.95 in ZREL net sales across 782 tickets (`pos_s01_tickets`) and 18 Z-reports (`pos_s01_z_reports`).
- Flash reporting views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_07`) cover 8 operating stores daily with zero reported voids.
- The 2 unresolved rows in `pos_sync_errors` do not alter posted `ZREL` register totals.
- Register reconciliations reflect 126 completed sessions from 2026-08-01 to 2026-08-07 across 18 terminal units.