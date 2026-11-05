# Store s06 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal shift block in `register_sessions` tracking drawer activity (360 total records). |
| Z-Report | End-of-day register balancing summary stored in `pos_s06_z_reports` (38 records through 2026-08-19). |
| Handover Window | Shift template transition between morning open (05:30) and afternoon coverage at 13:00. |
| Drawer Count | Physical cash verification logged in `cash_drawer_counts` at session close. |

## 2. Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 baseline is $10.92 across 1,625 tickets.
- **Tender Realization** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.gross_amount`); Store s06 realized $18,861.10 across 1,570 tenders against $17,736.92 in ticket sales.
- **Item Average Gross** = SUM(`pos_s06_ticket_items.gross_amount`) ÷ COUNT(`pos_s06_ticket_items.line_id`); Store s06 baseline is $4.52 across 4,038 items.
- **Drawer Discrepancy** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; network cash variance tracks at -$26.00 across 216 audits.

## 3. Status Encodings

| Stored value | Meaning | Counts in register totals |
| --- | --- | --- |
| `OPEN` | Active register session accepting drawer transactions. | Yes |
| `CLOSED` | Shift ended; session awaiting terminal cash audit. | Yes |
| `RECONCILED` | Verified cash drawer count matched against expected totals. | Yes |
| `ZREL` | Zero-value loyalty redemption release ticket. | No |

## 4. Reporting Caveats

- At simulation timestamp 2026-08-20 15:30:00, midday handover covers the morning template window (05:30–13:00).
- `pos_s06_z_reports` covers completed days through 2026-08-19 (38 reports); current 2026-08-20 shifts remain in `register_sessions`.
- POS sync failures network-wide stand at 9 rows in `pos_sync_errors`; inspect local registers if tenders fail to balance.
- Store operating hours and shift punches evaluate strictly in `America/Los_Angeles` local time.