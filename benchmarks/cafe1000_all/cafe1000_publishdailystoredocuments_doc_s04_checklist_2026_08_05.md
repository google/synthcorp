# Store s04 Opening and Closing Checklist Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Shift | Morning prep shift configured in `shift_templates` (earliest record 05:30). |
| Register Settlement | Daily register reconciliation logged in `register_reconciliations` and `cash_drawer_counts`. |
| Z-Report | Terminal end-of-day settlement batch stored in `pos_s04_z_reports` (8 rows). |
| Sanitation Check | Food safety and hygiene log entries captured in `sanitation_checks` (80 network rows). |

## Settlement and Inspection Metrics

- **Drawer Reconciliation Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`, evaluated across 90 recorded drawer counts (2026-08-01 to 2026-08-05).
- **POS Tender Balancing Ratio** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.total_amount`); s04 tenders record $3,414.25 across 310 rows against $3,231.25 across 329 tickets.
- **Ticket Item Line Average** = SUM(`pos_s04_ticket_items.amount`) ÷ COUNT(`pos_s04_ticket_items.id`); s04 item revenue is $3,321.50 across 768 lines ($4.32 average ticket item).
- **Equipment Temperature Threshold** = Monitored unit values captured in `temperature_readings` (320 network rows across operational equipment).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task audits must join `sanitation_checks` (80 rows) and `register_reconciliations` (90 rows) directly.
- `pos_s04_z_reports` covers 2026-08-01 through 2026-08-04 (8 records), while `register_reconciliations` extends through 2026-08-05.
- Tender settlements in `pos_s04_tenders` ($3,414.25, 310 rows) exceed ticket totals in `pos_s04_tickets` ($3,231.25, 329 rows) due to tip collections and tender adjustments.
- `store_hours` contains 0 rows; shift coverage rules rely on the 9 `shift_templates` spanning 05:30 to 13:00.