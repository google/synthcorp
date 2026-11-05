# Store s04 Opening and Closing Checklist Reference

Operational checklist reference covering Store s04 opening procedures, register settlement verification, and sanitation routines.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register closure summary; 18 rows in `pos_s04_z_reports` (2026-08-01 to 2026-08-09). |
| Register Session | Terminal operating window stored in `register_sessions` (180 network rows across 18 registers). |
| Drawer Count | Cash drawer audit logged in `cash_drawer_counts` (180 rows, 2026-08-01 to 2026-08-10). |
| Sanitation Check | Daily facility hygiene inspection recorded in `sanitation_checks` (160 rows, 2026-08-01 to 2026-08-10). |

## Metrics

- **Average Ticket Amount** = SUM(`amount`) / COUNT(`ticket_id`) from `pos_s04_tickets`; Store s04 baseline is $9.94 ($7,795.96 gross revenue across 784 tickets).
- **Tender Settlement Ratio** = COUNT(`tender_id`) / COUNT(`ticket_id`) using `pos_s04_tenders` and `pos_s04_tickets`; Store s04 has 741 tenders on 784 tickets ($8,220.02 gross amount, $11.09 average).
- **Item Attach Rate** = COUNT(`line_item_id`) / COUNT(`ticket_id`) using `pos_s04_ticket_items` and `pos_s04_tickets`; Store s04 holds 1,828 ticket items ($8,017.35 gross amount, $4.39 average).
- **Cash Variance Threshold** = SUM(`amount`) from `int_cash_variances`; store threshold target is $0.00 (network variance is $-3.00 across 36 rows, $-0.08 average).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist completion queries must reference `sanitation_checks` and `pos_s04_z_reports` directly.
- `pos_s04_z_reports` spans 2026-08-01 to 2026-08-09 (18 reports total, 2 per operating day), whereas `sanitation_checks` and `cash_drawer_counts` continue through 2026-08-10.
- `pos_s04_tenders` gross amount ($8,220.02) exceeds `pos_s04_tickets` gross revenue ($7,795.96); do not join tenders directly to ticket gross without isolating tender tip lines and transaction voids.
- Opening and closing shift assignments reference `shift_templates` (9 templates), where the earliest opening shift begins at `05:30` and closing shifts end after `13:00`.