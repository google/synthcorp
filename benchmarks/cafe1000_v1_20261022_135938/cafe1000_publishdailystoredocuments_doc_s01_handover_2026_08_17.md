# Store s01 Shift Handover Reference

Handover baseline for store s01 at simulation timestamp 2026-08-17 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal cycle in `register_sessions` tied to `cash_drawer_counts`. |
| Z-Report | Terminal end-of-day register summary recorded in `pos_s01_z_reports`. |
| Cash Variance | Discrepancy logged in `int_cash_variances` against tendered cash drawer totals. |
| Shift Assignment | Scheduled partner coverage window defined in `shift_templates` (05:30 to 13:00). |

## Bespoke Metrics

- **Average Ticket Amount** = SUM(`pos_s01_tickets.gross_amount`) / COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline is $10.61 across 2,062 tickets ($21,870.57 total).
- **Items Per Ticket** = COUNT(`pos_s01_ticket_items.item_id`) / COUNT(`pos_s01_tickets.ticket_id`). Benchmark is 2.43 items (5,006 lines across 2,062 tickets).
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount`. Network-wide `int_cash_variances` logs 162 records totaling -$15.00 (-$0.09 average).
- **Tender Coverage** = SUM(`pos_s01_tenders.amount`) / SUM(`pos_s01_tickets.gross_amount`). Store s01 captured $23,305.75 across 1,999 tender transactions.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `OPEN` | Active register session awaiting midday reconciliation. | No |
| `CLOSED` | Shift finalized with a matching `register_reconciliations` record. | Yes |
| `ZREL` | Reconciled register batch clearance code. | Yes |
| `VOID` | Cancelled line or ticket logged in `receipt_voids` (255 system rows). | No |

## Reporting Caveats

- Simulation cutoff is 2026-08-17 15:30:00; midday shift punches in `time_punches` (1,044 network records) remain active.
- `pos_s01_z_reports` contains 48 closing records covering 2026-08-01 through 2026-08-16; midday 2026-08-17 sessions have not generated a Z-report.
- Store s01 records 1,999 tender transactions against 2,062 tickets; difference represents split or non-tendered draft receipts.
- Hardware configuration is bounded to 18 active registers in `pos_terminal_configs` across 26 enterprise store properties.