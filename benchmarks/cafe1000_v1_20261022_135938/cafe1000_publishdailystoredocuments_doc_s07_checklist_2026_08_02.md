# Store s07 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal settlement record in `pos_s07_z_reports` generated at register close. |
| Register Reconciliation | Balancing record in `register_reconciliations` matching drawer counts to tenders. |
| Sanitation Check | Food safety and cleanliness logging in `sanitation_checks`. |
| Shift Template | Preconfigured labor shift in `shift_templates` defining opening and daytime coverage. |

## 2. Settlement and Operational Metrics

- **Average Ticket Size** = SUM(`gross_revenue`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`. Store s07 evaluates to $820.30 ÷ 90 = $9.11.
- **Average Item Revenue** = SUM(`gross_revenue`) ÷ COUNT(`ticket_item_id`) from `pos_s07_ticket_items`. Store s07 evaluates to $844.25 ÷ 203 = $4.16.
- **Average Tender Amount** = SUM(`gross_revenue`) ÷ COUNT(`tender_id`) from `pos_s07_tenders`. Store s07 evaluates to $890.03 ÷ 88 = $10.11.
- **Items per Ticket** = COUNT(`item_id`) ÷ COUNT(`ticket_id`). Store s07 attach rate evaluates to 203 ÷ 90 = 2.26 items per ticket.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on `pos_s07_z_reports` (2 rows) and network `sanitation_checks` (32 rows).
- Operational records for `pos_s07_z_reports` cover only 2026-08-01 (2 settlement records); no closing Z-reports are recorded for 2026-08-02 as of 2026-08-02 15:30:00.
- Total tender value in `pos_s07_tenders` ($890.03 across 88 tenders) exceeds ticket sales ($820.30 across 90 tickets), indicating over-tenders, tips, or unlinked tenders.
- Opening shift template window in `shift_templates` spans 05:30 to 13:00; temperature monitoring references 128 network readings in `temperature_readings`.