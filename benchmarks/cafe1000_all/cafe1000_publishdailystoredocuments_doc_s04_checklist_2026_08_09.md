# Store s04 Opening and Closing Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day POS settlement summary stored in `pos_s04_z_reports` (16 records). |
| Grinder Dial-In | Morning opening calibration record in `grinder_calibrations` (146 network rows). |
| Sanitation Check | Routine sanitation log recorded in `sanitation_checks` (144 network rows). |
| Temperature Reading | Food safety equipment check recorded in `temperature_readings` (576 network rows). |

## Verification Metrics and Thresholds

- **Average Ticket Amount** = SUM(`pos_s04_tickets.total_amount`) / COUNT(`pos_s04_tickets.ticket_id`); baseline is $9.75 across 696 tickets ($6,782.78 total).
- **Basket Item Density** = COUNT(`pos_s04_ticket_items.ticket_item_id`) / COUNT(`pos_s04_tickets.ticket_id`); baseline is 2.30 items per ticket (1,601 items totaling $6,978.60).
- **Register Tender Settlement** = SUM(`pos_s04_tenders.amount`); Store s04 settles 656 transactions totaling $7,132.89 against the 16 `pos_s04_z_reports`.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`; verified during opening dial-in between 17.0 and 38.0.
- **Opening Shift Window** = Opening duty checklist starts at 05:30 per `shift_templates`.

## Reporting Caveats

- Operating checklist records for Store s04 span 2026-08-01 through 2026-08-08; closing reports for 2026-08-09 post after evening reconciliation.
- Checklist completion tables `store_tasks` and `store_task_completions` currently contain 0 rows; task validation must read `sanitation_checks` (144 rows) and `temperature_readings` (576 rows).
- Total tender gross ($7,132.89 across 656 rows) exceeds ticket gross ($6,782.78 across 696 rows) due to card settlement processing and tip allocation.
- Network cash drawers record a cumulative -$1.00 discrepancy across 18 registers in `int_cash_variances`.