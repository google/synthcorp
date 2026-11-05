# Store s07 Shift Handover Note: Midday Operations

Operational reference for Store s07 register sessions, staffing coverage, and midday handover reconciliation as of 2026-08-05 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS shift period in `register_sessions`; opens with `cash_drawer_counts` and concludes with `register_reconciliations`. |
| Z-Report | End-of-day register closure record in `pos_z_reports` (`pos_s07_z_reports`). |
| Midday Handover | Operational checkpoint at shift change (template window 05:30 to 13:00 transition). |
| Tender Discrepancy | Variance between physical drawer count and POS system tender total in `pos_s07_tenders`. |

## Key Metrics & Formulas

- **Store s07 Average Ticket**: SUM(`pos_s07_tickets.amount`) / COUNT(`pos_s07_tickets.id`) = $9.22 benchmark ($3,107.85 across 337 tickets).
- **Store s07 Item Price Mean**: SUM(`pos_s07_ticket_items.amount`) / COUNT(`pos_s07_ticket_items.id`) = $4.29 ($3,202.50 across 747 line items).
- **Store s07 Tender Capture**: SUM(`pos_s07_tenders.amount`) / COUNT(`pos_s07_tenders.id`) = $10.22 ($3,340.42 across 327 tenders).
- **Network Drawer Coverage**: `register_reconciliations` count matches `cash_drawer_counts` at 90 total reconciliation events across the 18 active registers.

## Session & Register Status Encodings

| Stored Value | Meaning | Handover Reconciled |
| --- | --- | --- |
| `OPEN` | Active midday session; drawer in service, accepts tenders. | No |
| `CLOSED` | Shift ended; cash drawer pulled and counted in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Z-Report generated (`pos_s07_z_reports`), balanced against ledger. | Yes |
| `SYNC_ERROR` | Terminal communication fault (2 total events in `pos_sync_errors`). | Flagged |

## Reporting Caveats

- Store s07 ticket records span 2026-08-01 through 2026-08-04 in raw tables (`pos_s07_tickets`); 2026-08-05 midday tickets remain in unbatched local memory until session close.
- Exactly 8 Z-reports exist for Store s07 (`pos_s07_z_reports`); midday shift transitions do not generate Z-reports unless the terminal is fully closed for the day.
- Shift assignments across the network total 294 records with 294 matching `time_punches` and `break_records`, based on templates spanning 05:30 to 13:00.
- All store and scheduling locations operate strictly under the `America/Los_Angeles` timezone.