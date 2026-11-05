# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store s03 through 2026-08-23 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| POS Z-Report | Final end-of-day register settlement record in `pos_s03_z_reports` sealing daily drawer totals. |
| Drawer Variance | Difference between actual count in `cash_drawer_counts` and system expected cash in `register_reconciliations`. |
| Sanitation Check | Daily food safety, equipment cleaning, and hygiene logs captured in `sanitation_checks`. |
| Grinder Calibration | Dial-in record measuring espresso extraction grind size in `grinder_calibrations`. |

## Bespoke Metric Formulas & Thresholds

- **Register Settlement Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; threshold is exactly $0.00 (any non-zero variance flags manual audit).
- **Store s03 Average Ticket Value** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); baseline is $11.17 across 1,785 tickets ($19,946.82 gross).
- **Item Sales Multiplier** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); Store s03 benchmark is 2.55 items/ticket (4,546 items total).
- **Sanitation Compliance Rate** = COUNT(`sanitation_checks.check_id`) ÷ scheduled inspections; must meet 100% daily coverage across all operational days.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `Z-REPORTED` | Register session closed with verified Z-report; 44 records in `pos_s03_z_reports` (2026-08-01 to 2026-08-22). | Yes |
| `RECONCILED` | Balanced cash drawer count; matches across 414 records in `cash_drawer_counts` and `register_reconciliations`. | Yes |
| `CALIBRATED` | Dial-in calibration complete; stored values span 15.0 to 38.0 across 370 total `grinder_calibrations` logs. | Yes |
| `TEMP_PASS` | Equipment temp reading logged within safe parameters across 1,473 readings in `temperature_readings`. | Yes |

## Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` currently contain 0 rows; task compliance relies directly on `sanitation_checks` (368 rows network-wide) and `pos_s03_z_reports` (44 rows).
- POS tender reconciliation totals $21,124.11 across 1,718 records in `pos_s03_tenders`, exceeding ticket sales ($19,946.82) due to split-tender over-tendering and tip disbursements.
- Shift assignments span templates from 05:30 opening to 13:00 closing; time records align to timezone `America/Los_Angeles`.