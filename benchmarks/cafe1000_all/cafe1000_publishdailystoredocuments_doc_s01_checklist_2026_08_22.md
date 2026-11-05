# Store s01 Opening and Closing Checklist Reference

Operational checklist rules covering daily opening procedures, POS settlement verification, drawer balancing, and sanitation logs for Store s01.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement printout stored in `pos_s01_z_reports` / `pos_z_reports`. |
| Drawer Reconciliation | Variance check comparing counted cash against expected POS drawer balance in `register_reconciliations`. |
| Dial-in Waste | Coffee ground loss logged during opening calibration runs in `rpt_dial_in_wastage_daily`. |
| Sanitation Check | Food safety and cleaning verification routine recorded in `sanitation_checks` and `ops_mart_food_safety_daily`. |

## Key Metrics & Thresholds

- **Cash Drawer Variance** = `actual_amount` - `expected_amount` from `cash_drawer_counts` / `register_reconciliations`. Flags if absolute variance exceeds $0.00 (network int variance totaled -$18.00 across 252 logs).
- **Dial-in Calibration Target** = `grind_setting` from `grinder_calibrations`, within accepted operational range of 15.0 to 38.0.
- **Store s01 Ticket Average** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s01_tickets` ($30,402.94 across 2,737 tickets = $11.11 average).
- **Store s01 Tender Balance** = SUM(`amount`) from `pos_s01_tenders` ($32,430.36 across 2,655 tenders). Must reconcile against ticket totals + tip pools.

## Status Encodings

| Stored value | Meaning | Checklist Validated |
| --- | --- | --- |
| `05:30` | Earliest opening shift template time in `shift_templates`. | Yes |
| `13:00` | Latest mid-day shift template transition in `shift_templates`. | Yes |
| `America/Los_Angeles` | Base store operating timezone stored across `stores` and `dim_store`. | Yes |
| `ACTIVE_L2` | Active store operational compliance tier for task auditing. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task compliance relies on `pos_s01_z_reports` (63 rows) and `sanitation_checks` (352 rows across chain).
- Store s01 ticket data spans 2026-08-01 to 2026-08-21; 63 Z-reports confirm exactly 3 register closures per day across 21 operating days.
- Temperature checks and sanitation routines require join against `temperature_readings` (1,409 rows) and `sanitation_checks` (352 rows) as `ops_mart_task_compliance` has 0 rows.
- Shift punches for checklist sign-off are verified via `time_punches` (1,349 rows) against `shift_assignments` (1,349 rows).