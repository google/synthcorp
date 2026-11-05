# Store s07 Opening and Closing Checklist Reference

Operational rules for Store s07 opening routines, register reconciliation, and sanitation execution in timezone `America/Los_Angeles`.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Register settlement audit in `pos_s07_z_reports`; exactly 42 runs generated (2 daily) from 2026-08-01 to 2026-08-21. |
| Grinder Dial-In | Mandatory opening burr calibration recorded in `grinder_calibrations`. |
| Sanitation Check | Food safety and workstation cleaning check recorded in `sanitation_checks` (352 network rows). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` during opening setup and closing handover. |

## Settlement and Operational Metrics

- **Register Settlement Balance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.total_amount`); Store s07 tallies $20,369.70 across 1,695 tenders against $19,164.55 across 1,759 tickets.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting`; valid opening calibration settings must sit between 15.0 and 38.0.
- **Item Average Revenue** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); baseline is $4.53 across 4,352 items.
- **Daily Reconciliation Cadence** = COUNT(`pos_s07_z_reports.report_id`); exactly 2 settlement runs per operational day across 21 days of trading.

## Operational Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification must join directly to `sanitation_checks` (352 rows) and `pos_s07_z_reports` (42 rows).
- Opening shift template schedules commence at 05:30; closing shift handover template begins at 13:00.
- All store records evaluate under timezone `America/Los_Angeles`.
- Store s07 generated 1,759 raw POS tickets; do not join against `store_task_templates` for checklist completion status.