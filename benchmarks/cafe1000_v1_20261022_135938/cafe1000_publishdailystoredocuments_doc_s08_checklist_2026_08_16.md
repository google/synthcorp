# Store s08 Operational Checklist & Settlement Guide

## Terminology

| Term | Definition |
| --- | --- |
| Dial-in | Espresso calibration logged in `grinder_calibrations` (range 16.0 to 38.0). |
| Z-Report | End-of-day register closure record in `pos_s08_z_reports` (30 runs logged). |
| Drawer Reconciliation | Settlement verification stored in `register_reconciliations` (288 rows). |
| Sanitation Check | Food safety and routine cleanliness check in `sanitation_checks` (256 rows). |

## Bespoke Metrics & Thresholds

- **Cash Variance** = SUM(`variance_amount`) from `int_cash_variances`; network total is -$6.00 across 144 records ($-0.04 average).
- **Grinder Calibration Range** = `calibration_setting` from `grinder_calibrations`; operational boundaries are 16.0 (minimum) to 38.0 (maximum).
- **Store s08 Average Ticket** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s08_tickets`; baseline is $10.41 ($13,932.49 gross across 1,339 tickets).
- **Tender Variance Ratio** = SUM(`tender_amount`) from `pos_s08_tenders` ($14,879.49, 1,294 rows) divided by `pos_s08_tickets` gross ($13,932.49); premium reflects tip capture.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `RECONCILED` | Drawer count matches terminal tender totals in `register_reconciliations`. | Yes |
| `OPEN` | Active register drawer session in `register_sessions`. | No |
| `ZREL` | Zero-balance loyalty release event (`view_member_zrel_count_...`). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing must query `sanitation_checks` (256 rows) and `register_reconciliations` (288 rows) directly.
- `pos_s08_z_reports` covers 2026-08-01 through 2026-08-15 (30 batches); 2026-08-16 closing is unfinalized as of simulation timestamp 2026-08-16 15:30:00.
- Store s08 tenders ($14,879.49 across 1,294 tenders) exceed ticket gross revenue ($13,932.49 across 1,339 tickets) due to tip adjustments and multi-tender splits.
- Tables `hourly_traffic_s08_wk1` through `wk4` have 0 rows; hourly traffic must be pulled from `int_hourly_store_sales` (151 rows).