# Store s02 Opening and Closing Reference

Store s02 operational checklist data spans 2026-08-01 through 2026-08-07 in timezone `America/Los_Angeles`.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Espresso calibration logged in `grinder_calibrations` prior to shift template start at 05:30. |
| Sanitation Check | Food hygiene routines logged in `sanitation_checks` across the operational window. |
| Register Session | POS terminal shift tracking logged in `register_sessions` and verified in `register_reconciliations`. |
| Z-Report | Shift-end register settlement report logged in `pos_s02_z_reports`. |

## Metrics and Formulas

- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.total_amount`). Store s02 recorded $6,858.63 across 715 tenders versus $6,471.99 across 745 tickets.
- **Average Ticket Value** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $8.69 per ticket ($6,471.99 gross from 745 tickets).
- **Average Item Value** = SUM(`pos_s02_ticket_items.amount`) ÷ COUNT(`pos_s02_ticket_items.item_id`). Store s02 baseline is $4.30 across 1,554 items ($6,677.75 gross).
- **Grinder Calibration Range** = Acceptable grind size in `grinder_calibrations.setting_value`. Bounded between 18.0 and 38.0.

## Reporting Caveats

- `pos_s02_z_reports` contains 18 records covering 2026-08-01 through 2026-08-06; 2026-08-07 has no closing Z-reports logged.
- Tables `store_tasks` and `store_task_completions` contain 0 rows; checklist execution queries must reference `sanitation_checks` and `pos_s02_z_reports` directly.
- Tender count (715) does not match ticket count (745) due to split payments and multi-tender settlements.
- All operating templates begin at 05:30 in `America/Los_Angeles`; queries checking opening routine timeliness must truncate timestamps to store local time.