# Store s03 Shift Handover Reference

Simulation state as of 2026-08-19 15:30:00 (America/Los_Angeles). Cumulative store s03 POS throughput: 1,456 tickets ($15,638.84), 3,590 ticket items ($16,114.40), 1,404 tenders ($16,612.62), and 36 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal operating window in `register_sessions` tied to `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closure record in `pos_s03_z_reports` (36 runs through 2026-08-18). |
| Midday Handover | Midday shift transfer between shift template windows (05:30 open, 13:00 swing). |
| Drawer Reconciliation | Variance balance between counted drawer cash and expected tenders in `register_reconciliations`. |

## Metrics & Thresholds

- **Session Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Threshold is strictly $0.00; non-zero values flag an audit.
- **Store Average Ticket** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline is $10.74 across 1,456 tickets.
- **Basket Item Attach Rate** = COUNT(`pos_s03_ticket_items.line_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 average is 2.47 items per ticket.
- **Tender Settlement Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.total_amount`). Store s03 tenders total $16,612.62 against $15,638.84 gross tickets.

## Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions` currently processing tickets. | No |
| `CLOSED` | Completed register session with final counts in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Verified session matching tenders in `register_reconciliations`. | Yes |
| `VOID` | Cancelled order recorded in `pos_voids_raw` (253 rows total across stores). | No |

## Reporting Caveats

- Closed Z-reports (`pos_s03_z_reports`) cover 2026-08-01 through 2026-08-18 (36 records); live 2026-08-19 midday sessions remain unclosed in `register_sessions`.
- All timestamps reflect America/Los_Angeles; staffing templates partition at 05:30 and 13:00.
- Refunds (32 network records, $168.00) do not post as negative ticket rows and must be queried from `refunds`.
- Store s03 contains 1,404 tender entries for 1,456 tickets; do not assume a 1:1 join between tickets and tenders.