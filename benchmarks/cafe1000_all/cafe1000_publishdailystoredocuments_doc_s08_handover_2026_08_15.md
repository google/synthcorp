# Store s08 Shift Handover Reference

Store s08 operational state (2026-08-01 to 2026-08-15 15:30:00): 1,244 tickets ($12,773.22), 2,962 ticket items ($13,186.60), 1,200 tenders ($13,621.68), and 28 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Transition checkpoint at 15:30:00 from morning shift (start 05:30) to evening staffing. |
| Register Session | Active terminal period in `register_sessions` tied to `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | POS register closing summary in `pos_s08_z_reports` (28 runs through 2026-08-14). |
| Sync Error | POS terminal transaction sync failure logged in `pos_sync_errors` (7 total system events). |

## Metrics and Thresholds

- **Average Ticket** = SUM(`pos_s08_tickets.gross_revenue`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is $10.27 across 1,244 tickets.
- **Item Basket Depth** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); runs at 2.38 items/ticket (2,962 items ÷ 1,244 tickets).
- **Tender Capture Total** = SUM(`pos_s08_tenders.amount`); total captured tender is $13,621.68 across 1,200 transactions (avg $11.35).
- **Average Item Yield** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`); s08 baseline is $4.45 per item.

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `pos_s08_tickets` | Completed POS ticket record (1,244 rows). | Yes |
| `pos_s08_z_reports` | Finalized daily register reconciliation (28 rows). | Yes |
| `pos_sync_errors` | Unsynchronized terminal transmission error (7 rows). | No |
| `pos_terminal_configs` | Active hardware terminal terminal setup (18 chain registers). | No |

## Reporting Caveats

- `pos_s08_z_reports` covers 2026-08-01 through 2026-08-14; the midday 2026-08-15 session remains open until end-of-day close.
- Shift templates start between 05:30 and 13:00; midday handover staffing pulls from active `shift_assignments`.
- Network transmission faults are logged in `pos_sync_errors` (7 records across POS export runs).
- All store registers operate under the `America/Los_Angeles` timezone per `dim_store`.