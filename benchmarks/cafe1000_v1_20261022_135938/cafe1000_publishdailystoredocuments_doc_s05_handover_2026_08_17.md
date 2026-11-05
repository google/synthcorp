# Store s05 Shift Handover Reference Note

Operational snapshot for store s05 as of 2026-08-17 15:30:00 America/Los_Angeles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier assignment period logged in `register_sessions` (306 chain rows). |
| Cash Drawer Reconciliation | Balance check matching `cash_drawer_counts` against `register_reconciliations`. |
| Z-Report | Final end-of-day register batch settlement stored in `pos_s05_z_reports` (32 records). |
| Shift Assignment | Scheduled partner coverage linked between `shift_assignments` and `time_punches`. |

## 2. Metrics & Formulas

- **Average Ticket Revenue** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline is $10.55 across 1,350 tickets ($14,238.30 gross).
- **Basket Line Depth** = COUNT(`pos_s05_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Baseline is 2.41 (3,260 lines across 1,350 tickets).
- **Tender Realization Rate** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.gross_amount`). Store s05 tenders total $15,056.34 across 1,304 tenders.
- **Drawer Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Tolerated threshold is $0.00.

## 3. Register & Reconciliation Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active midday session; drawer in service at 15:30:00. | Yes |
| `CLOSED` | Completed register shift with final cash drawer count. | Yes |
| `ZREL` | Reconciled register closure batch in `pos_s05_z_reports`. | Yes |
| `SYNC_ERROR` | POS transmission failure; tracked in `pos_sync_errors` (8 network errors). | No |

## 4. Reporting Caveats

- Midday handover at 15:30:00 captures shifts starting from template open (05:30); active afternoon punches remain open.
- Store s05 Z-reports in `pos_s05_z_reports` cover 2026-08-01 through 2026-08-16; date 2026-08-17 reconciles at end-of-day.
- Staffing time punches match assignments (1,044 rows across the network); do not join punches to unpaid break intervals.
- Delivery partner tickets (DoorDash/UberEats) post outside register cash reconciliation; tender totals exclude digital escrow payouts.