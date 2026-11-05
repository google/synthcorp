# Store s06 Opening and Closing Checklist Reference

Operational baseline for Store s06 (`America/Los_Angeles`) across the active logging window (2026-08-01 through 2026-08-26): 2,163 tickets ($25,430.41 gross revenue), 5,754 ticket items ($26,177.85), and 52 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement verification record logged in `pos_s06_z_reports` (52 rows). |
| Drawer Settlement | Beginning and closing physical cash audits tracked in `cash_drawer_counts` (486 network rows). |
| Register Session | Terminal operational interval between opening sign-in and closing count (`register_sessions`, 492 network rows). |
| Sanitation Check | Daily facility sanitation inspection logged in `sanitation_checks` (432 network rows). |

## Bespoke Metrics

- **Register Settlement Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_z_reports.gross_sales`). Evaluated per register day; threshold is $0.00.
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is 2.66 items/ticket (5,754 items across 2,163 tickets).
- **Daily Settlement Frequency** = COUNT(`pos_s06_z_reports.report_id`) ÷ operational days. Store s06 target and actual is 2.0 Z-reports per day (52 reports over 26 days).
- **Average Settled Tender** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`). Store s06 baseline is $12.96 ($27,102.83 across 2,091 tenders).

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ZREL` | Fully reconciled register shift settlement state. | Yes |
| `COMPLETED` | Successfully settled POS sales ticket in `pos_s06_tickets`. | Yes |
| `VOID` | Cancelled order line or ticket; tracked in `receipt_voids` (400 network rows). | No |
| `REFUND` | Paid out transaction reversal (`refunds`, 48 network rows, $352.00). | No |

## Reporting Caveats

- Workflow tables `store_tasks`, `store_task_completions`, and `fct_store_tasks` contain 0 rows; task auditing must query `pos_s06_z_reports` and `sanitation_checks` directly.
- Store s06 operational POS records end on 2026-08-26; 2026-08-27 register sessions are unclosed as the simulation ends at 15:30:00.
- Opening shift tasks execute starting at 05:30 `America/Los_Angeles` per `shift_templates`; earlier timestamps indicate POS terminal clock drift.
- Sanitation completion requires pairing `sanitation_checks` (432 rows) against equipment `temperature_readings` (1,729 rows network-wide).