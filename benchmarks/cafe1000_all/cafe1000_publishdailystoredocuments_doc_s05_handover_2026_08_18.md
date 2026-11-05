# Store s05 Shift Handover Reference

Daily operational summary for Store s05 register sessions, staffing coverage, and midday drawer reconciliation as of 2026-08-18 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal operating window logged in `register_sessions`. |
| Z-Report | Final end-of-day register closure report logged in `pos_s05_z_reports`. |
| Midday Handover | Transition count transferring drawer custody between morning (05:30 template) and afternoon coverage. |
| Drawer Variance | Difference between physical cash counted in `cash_drawer_counts` and tracked system sales in `register_reconciliations`. |

## Operational Metrics

- **Average Ticket Amount** = SUM(`pos_s05_tickets.total_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); Store s05 baseline is $10.59 across 1,422 tickets ($15,054.51 gross).
- **Item Attach Rate** = COUNT(`pos_s05_ticket_items.line_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); Store s05 averages 2.42 items per ticket (3,441 items, $15,466.50 gross, $4.49 average).
- **Tender Realization** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.total_amount`); Store s05 stands at 1.057 ($15,916.20 across 1,373 tenders vs. $15,054.51 ticket totals) due to tip inclusions.
- **Drawer Discrepancy Flag** = ABS(`cash_drawer_counts.amount` − `register_reconciliations.expected_amount`); variance exceeding ±$5.00 triggers an escalation review.

## Register Session Statuses

| Stored value | Meaning | Active in handover |
| --- | --- | --- |
| `OPEN` | Register actively processing transactions in `register_sessions`. | Yes |
| `PENDING_RECON` | Drawer closed at midday shift break; awaiting count in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Midday count validated against expected sales in `register_reconciliations`. | No |
| `CLOSED` | Shift finalized; Z-report exported to `pos_s05_z_reports`. | No |

## Reporting Caveats

- `pos_s05_z_reports` contains 34 finalized records from 2026-08-01 through 2026-08-17; the 2026-08-18 business day remains open at the 15:30:00 midday cut.
- Shift assignments follow the 05:30 morning template; midday turnover does not reset cumulative employee punch hours in `shift_assignments` (1,107 rows system-wide).
- Tender counts in `pos_s05_tenders` (1,373 records) exclude external delivery channel dispatches, which settle separately via delivery partner logs.
- Store tip allocations accrued during register sessions settle to `tip_pools` (144 runs system-wide) and must not be counted as drawer cash surplus.