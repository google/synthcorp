# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement report (`pos_s01_z_reports`, 21 rows spanning 2026-08-01 to 2026-08-07). |
| Drawer Count | Cash reconciliation count per terminal shift (`cash_drawer_counts`, 144 network records). |
| Sanitation Check | Food-contact and facility hygiene inspection log (`sanitation_checks`, 128 network records). |
| Dial-in Calibration | Morning espresso grind setting verification (`grinder_calibrations`, 128 records, range 17.0 to 38.0). |

## Bespoke Metrics & Formulas

- **Store s01 Tender Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.amount`); baseline tender volume is $9,163.31 across 888 tenders versus $8,616.56 across 918 tickets.
- **Store s01 Basket Size** = COUNT(`pos_s01_ticket_items.item_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`); evaluates to 2.23 (2,049 items across 918 tickets, averaging $4.33 per item).
- **Average Ticket Value** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); s01 benchmark is $9.39 ($8,616.56 total).
- **Grinder Calibration Threshold** = `grinder_calibrations.calibration_value` must sit between 17.0 and 38.0 during opening checklist verification.

## Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session initiated during opening checklist (`register_sessions`). | No |
| `CLOSED` | Completed register session awaiting final reconciliation count. | Yes |
| `RECONCILED` | Balanced drawer count matching Z-report (`register_reconciliations`). | Yes |
| `PASSED` | Completed sanitation check meeting hygiene standard (`sanitation_checks`). | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification relies directly on `register_reconciliations` (144 rows) and `sanitation_checks` (128 rows).
- `pos_s01_z_reports` covers 2026-08-01 through 2026-08-07, whereas raw sessions in `register_sessions` extend to simulation time 2026-08-08 15:30:00.
- Shift assignments begin at 05:30 per `shift_templates` (earliest record 05:30, latest 13:00); opening checklists must execute before register session start.
- `water_filter_changes` contains 16 rows logged strictly on 2026-08-07; this is a periodic maintenance event, not a daily opening routine.