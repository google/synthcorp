# Store s06 Opening & Closing Checklist Reference

Operational checklist reference covering shift opening routines, register settlement, and sanitation verifications for Store s06.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Shift drawer lifecycle in `register_sessions` (270 total chain rows) bound to `registers` (18 chain rows). |
| Z-Report | End-of-day register settlement generated in `pos_s06_z_reports` (28 rows) and mirrored in `pos_z_reports` (237 rows chain-wide). |
| Drawer Reconciliation | Variance check comparing counted cash in `cash_drawer_counts` against `register_reconciliations` (270 rows). |
| Sanitation Check | Food-safety routine logged in `sanitation_checks` (240 rows chain-wide, 2026-08-01 to 2026-08-15). |

## 2. Bespoke Metrics & Formulas

- **Store s06 POS Ticket Volume**: 1,154 tickets in `pos_s06_tickets` totaling $12,164.92 gross revenue (average ticket $10.54).
- **Store s06 Tender Settlement**: 1,116 tenders in `pos_s06_tenders` totaling $12,895.14 (average $11.55).
- **Store s06 Item Revenue**: 2,789 lines in `pos_s06_ticket_items` totaling $12,530.25 (average item $4.49).
- **Shift Opening Equipment Calibration**: Dial-in grind range bound between 16.0 and 38.0 based on `grinder_calibrations` (242 log rows).
- **Cash Variance Threshold**: Sum of variance across `int_cash_variances` (126 rows, total -$15.00, average -$0.12).

## 3. Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `pos_s06_z_reports` (28 rows) | Completed register settlement per terminal/shift | Yes |
| `sanitation_checks` (240 rows) | Mandatory opening/closing food-safety inspection | Yes |
| `temperature_readings` (960 rows) | Routine equipment log (refrigeration/holding) | Yes |
| `pos_sync_errors` (7 rows) | Failed POS export batch synchronization | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification must rely on `pos_s06_z_reports` and `sanitation_checks`.
- Store operational window across `pos_s06_z_reports`, `pos_s06_tickets`, and raw logs runs from 2026-08-01 through 2026-08-14.
- All store timestamps default to timezone `America/Los_Angeles` per `dim_store` and `stores`.
- Register reconciliations require cross-referencing `pos_s06_tenders` ($12,895.14 across 1,116 transactions) against card settlements and drawer counts.