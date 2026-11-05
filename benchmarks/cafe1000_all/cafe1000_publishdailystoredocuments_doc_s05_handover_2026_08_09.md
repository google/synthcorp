# Store s05 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer interval logged in `register_sessions` and tied to `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing record stored in `pos_s05_z_reports`. |
| Tender | Completed payment record in `pos_s05_tenders` linked to a ticket. |
| Midday Turnover | Handover interval dividing morning coverage (starts 05:30) and afternoon shifts (starts 13:00). |

## Handover Metrics & Formulas

- **Average Ticket Amount** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`ticket_id`); baseline is $9.51 (677 tickets totaling $6,437.01).
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.amount`); Store s05 totals $6,777.78 across 650 tenders versus $6,437.01 gross tickets.
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount` logged in `int_cash_variances`; threshold is $0.00 (network pool logged $-1.00 across 18 records).
- **Line Attach Rate** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); baseline is 2.25 items/ticket (1,526 items totaling $6,628.40).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions` awaiting handover count. | No |
| `CLOSED` | Completed register session with final `cash_drawer_counts` submitted. | Yes |
| `RECONCILED` | Shift audit completed in `register_reconciliations`. | Yes |
| `ZREL` | Register session posted and sealed in `pos_s05_z_reports`. | Yes |

## Reporting Caveats

- `pos_s05_z_reports` contains 16 sealed reports spanning 2026-08-01 through 2026-08-08; midday operations on 2026-08-09 reflect unsealed active sessions.
- Tender gross ($6,777.78 across 650 records) exceeds ticket gross ($6,437.01 across 677 records) due to customer tips and over-tendering.
- Operational shifts align with `shift_templates` spanning 05:30 to 13:00; time punches logged after 13:00 belong to the evening shift.
- All timestamps reflect local store operations in `America/Los_Angeles`.