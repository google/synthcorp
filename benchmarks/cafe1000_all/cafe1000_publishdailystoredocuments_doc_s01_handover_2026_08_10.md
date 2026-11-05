# Store s01 Shift Handover Reference Note

Simulation timestamp: 2026-08-10 15:30:00. Store s01 cumulative metrics reflect 1,192 tickets, 2,755 ticket items, and 1,155 tenders across 27 Z-reports (2026-08-01 to 2026-08-09).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active till window recorded in `register_sessions` (180 chain rows) tied to `cash_drawer_counts`. |
| Midday Handover | Midday operational transfer checkpoint at 15:30:00 following morning shifts (05:30 to 13:00). |
| Inspection Finding | Deficiencies logged during environmental health review; 3 findings logged on 2026-08-10 10:00:00. |
| Cash Variance | Discrepancy between drawer count and expected tender in `int_cash_variances` (chain sum: -$3.00). |

## 2. Operational Metrics & Thresholds

- **Store s01 Average Ticket Amount** = `SUM(pos_s01_tickets.amount)` ÷ `COUNT(pos_s01_tickets.ticket_id)`; evaluates to $9.86 ($11,752.59 total across 1,192 tickets).
- **Store s01 Item Basket Size** = `COUNT(pos_s01_ticket_items.item_id)` ÷ `COUNT(pos_s01_tickets.ticket_id)`; evaluates to 2.31 items ($12,085.20 gross).
- **Store s01 Tender Realization** = `SUM(pos_s01_tenders.amount)` ÷ `SUM(pos_s01_tickets.amount)`; evaluates to 1.067 ($12,541.79 tendered vs $11,752.59 ticketed).
- **Network Cash Variance Rate** = `SUM(int_cash_variances.variance_amount)` ÷ `COUNT(*)`; evaluates to -$0.08 per drawer count across 36 records.
- **Grinder Calibration Band** = Stored setting in `grinder_calibrations`; strict operating threshold is 16.0 to 38.0.

## 3. Midday Operational Log & Staffing Coverage

- **Shift coverage**: Network labor tracks 596 shift assignments, 596 time punches, and 596 break records spanning 9 shift templates (opening template starts 05:30, morning handover closes 13:00).
- **Health inspection**: 1 health inspection occurred on 2026-08-10 10:00:00 producing 3 inspection findings; 0 corrective actions are currently logged.
- **Hardware footprint**: 18 total active registers across 20 stores; store s01 terminal configuration maps to version release 2026-08-01 02:00:00.

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 27 records ending on 2026-08-09; midday handover queries on 2026-08-10 must query unbatched tables `pos_s01_tickets` and `pos_s01_tenders`.
- `store_hours`, `store_tasks`, and `store_task_completions` contain 0 rows; labor tracking must join directly to `time_punches` and `sched_time_clock`.
- Chain drawer counts in `cash_drawer_counts` and `register_reconciliations` total exactly 180 rows from 2026-08-01 to 2026-08-10.