# Store s06 Opening and Closing Checklist Reference

## Operational Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement generated in `pos_s06_z_reports` (24 records from 2026-08-01 to 2026-08-12). |
| Register Session | Active POS shift logged in `register_sessions` (234 network rows), tied to `cash_drawer_counts`. |
| Sanitation Check | Food safety and routine hygiene audit logged in `sanitation_checks` (208 network records). |
| Drawer Reconciliation | Cash drawer verification stored in `register_reconciliations` (234 records) and `int_cash_variances`. |

## Settlement and Verification Metrics

- **Gross Settlement Tender Total** = SUM(`pos_s06_tenders.amount`); Store s06 generated $10,838.67 across 961 tenders.
- **Average Ticket Value** = SUM(`pos_s06_tickets.amount`) / COUNT(`pos_s06_tickets.ticket_id`); Store s06 generated $10,214.68 across 993 tickets, averaging $10.29 per ticket.
- **Item Sales Margin** = SUM(`pos_s06_ticket_items.amount`); Store s06 logged 2,356 ticket items totaling $10,533.05 (average $4.47).
- **Cash Drawer Variance** = SUM(`int_cash_variances.variance_amount`); network-wide variance equals $-11.00 across 90 records (average $-0.12).
- **Shift Operating Window** = MIN(`shift_templates.start_time`) to MAX(`shift_templates.end_time`); opening starts at 05:30 and closing templates end at 13:00.

## Reporting Caveats

- Operating tasks in `store_tasks` and `store_task_completions` contain 0 rows; checklist audit queries must join `pos_s06_z_reports`, `sanitation_checks` (208 rows), and `temperature_readings` (832 rows).
- Store s06 operates in `America/Los_Angeles`; timestamp filtering must align to local store time rather than UTC.
- `pos_s06_z_reports` spans 2026-08-01 to 2026-08-12; closing checklist data for 2026-08-13 is incomplete as the simulation timestamp is 2026-08-13 15:30:00.
- `store_task_templates` contains 12 baseline checklist configurations, but operational execution must be validated against `register_reconciliations` (234 network rows).