# Store s08 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | End-of-day register closure net sales balance derived from Z-reports. |
| Sales Flash | Daily provisional revenue summary compiled across stores 1 through 8. |
| Void Count | Sum of cancelled ticket records prior to register settlement. |
| Register Session | Terminal operating shift logged in `register_sessions` (510 rows total). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` (or store table `pos_s08_z_reports`); Store 8 records $1,150.93 against network total flash sales of $10,178.42 across 8 stores.
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids` (414 system rows) or `pos_voids_raw` (373 rows); flash threshold requires 0 voids (Store 8 current value = 0).
- **Z-Report Tender Variance** = SUM(`amount`) from `pos_s08_tenders` ($28,695.27 across 2,276 rows) minus ticket totals in `pos_s08_tickets` ($26,916.60 across 2,356 rows).
- **Daily Reconciliation Threshold** = Total variance between cash drawer counts (`cash_drawer_counts`, 504 rows) and `register_reconciliations` (504 rows) must equal $0.00.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Closed register daily summary balance | Yes |
| `COMPLETED` | Fully settled ticket item in `pos_s08_ticket_items` (6,117 rows) | Yes |
| `VOID` | Voided transaction line excluded from flash revenue | No |
| `REFUND` | Processed transaction reversal in `refunds` (48 rows, $352.00) | No |

## Reporting Caveats

- Flash tables `view_daily_sales_flash_summary_2026_08_01` through `view_daily_sales_flash_summary_2026_08_28` strictly report 8 store records per daily partition.
- Store 8 flash sales of $1,150.93 represent provisional daypart sales; cumulative period revenue reaches $26,916.60 across 54 Z-reports in `pos_s08_z_reports`.
- Void counts in daily flash views default to 0 across all 8 reporting locations (Store 1: $1,523.91, Store 2: $1,685.49, Store 3: $1,216.78, Store 4: $1,050.70, Store 5: $1,210.57, Store 6: $1,202.31, Store 7: $1,137.72, Store 8: $1,150.93).
- Shift reconciliations spanning past the 2026-08-28 15:30:00 simulation timestamp remain unclosed in `register_sessions`.