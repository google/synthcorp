# Store s01 Opening and Closing Checklist Reference

Operational window 2026-08-01 to 2026-08-11 as of simulation timestamp 2026-08-11 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Opening routines initiated during the 05:30 morning shift window defined in `shift_templates`. |
| Z-Report Settlement | End-of-day register balancing record stored in `pos_s01_z_reports` verifying daily terminal tender totals. |
| Sanitation Check | Routine sanitation log entry in `sanitation_checks` accompanied by equipment readings in `temperature_readings`. |
| Register Reconciliation | Day-end verification balancing `pos_s01_tenders` against drawer cash and card processor totals. |

## 2. Bespoke Metrics

- **Average Ticket Amount** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline is $10.04 across 1,319 tickets ($13,245.16 total revenue).
- **Items Per Ticket** = COUNT(`pos_s01_ticket_items.item_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`). Store s01 attach average is 2.34 items (3,084 items totaling $13,620.75).
- **Tender Settlement Total** = SUM(`pos_s01_tenders.amount`). Store s01 processed $14,118.90 across 1,277 tenders (average ticket $11.06).
- **Sanitation Log Rate** = COUNT(`sanitation_checks.check_id`) per reporting period. System-wide log volume is 176 records alongside 704 `temperature_readings`.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task verification queries must reference `store_task_templates` (12 rows) and physical logs in `sanitation_checks` (176 rows).
- Store s01 register reconciliations (`pos_s01_z_reports`) cover 30 records from 2026-08-01 through 2026-08-10; closing records for 2026-08-11 are not finalized prior to end-of-day.
- Network POS sync discrepancies exist; 3 rows are logged in `pos_sync_errors`, which can cause minor variance between `pos_s01_tickets` ($13,245.16) and `pos_s01_tenders` ($14,118.90).
- Shift scheduling covers 9 templates in `shift_templates`, ranging from earliest opening punch at 05:30 to close transition at 13:00.