# Store s06 Shift Handover Reference Note

Operational status as of 2026-08-24 15:30:00 (America/Los_Angeles). Midday handover covers register sessions, shift coverage, and POS settlement status.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating window in `register_sessions`; reconciles against `cash_drawer_counts`. |
| Z-Report | Final daily terminal settlement export in `pos_s06_z_reports` (46 rows through 2026-08-23). |
| Shift Assignment | Planned employee coverage window in `shift_assignments` (1,476 chainwide records). |
| Midday Handover | Operational exchange between 05:30 open templates and 13:00 afternoon templates. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); s06 benchmark is $11.45 across 1,934 tickets ($22,151.05 gross).
- **Item Average Yield** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.item_id`); s06 benchmark is $4.54 across 5,024 items ($22,813.85 gross).
- **Average Tender Settlement** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); s06 benchmark is $12.63 across 1,871 tenders ($23,624.89 gross).
- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00 for clean closure.

## 3. Status Encodings

| Stored value | Meaning | Counts toward totals |
| --- | --- | --- |
| `OPEN` | Active register session during current midday shift. | Yes |
| `CLOSED` | Completed register session transferred to evening staff. | Yes |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations` (432 chainwide). | Yes |
| `VOID` | Cancelled item in `pos_voids_raw`; excluded from tender revenue. | No |

## 4. Reporting Caveats

- `pos_s06_z_reports` reflects 46 closed reports ending 2026-08-23; transactions for 2026-08-24 are live in `pos_s06_tickets` and unresolved in Z-totals.
- Chainwide `cash_drawer_counts` has 432 rows against 438 `register_sessions`; exactly 6 active drawer sessions across the chain remain open at 15:30:00.
- Staffing shifts span templates starting at 05:30 and 13:00; break records and punches match 1:1 across 1,476 entries.
- Online orders through delivery channels do not balance inside register cash drawers; audit them separately in `dd_orders` and `ue_orders`.