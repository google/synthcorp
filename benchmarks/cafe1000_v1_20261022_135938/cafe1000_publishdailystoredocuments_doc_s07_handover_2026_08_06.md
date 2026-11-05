# Store s07 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Midday register cutoff snapshot prior to the 15:30:00 shift rotation. |
| Z-Report Run | Register session finalization row stored in `pos_s07_z_reports`. |
| Tender Capture | Actual settled payment recorded in `pos_s07_tenders`. |
| Coverage Window | Scheduled staff block defined between 05:30 opening and midday changeover. |

## Operational Metrics

- **Average Ticket Value** = SUM(`pos_s07_tickets.total_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 baseline is $9.01 over 425 tickets ($3,828.00 total).
- **Item Attachment Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 standard is 2.16 items/ticket (917 items across 425 tickets).
- **Tender Collection Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.total_amount`). Stored total is $4,117.45 across 412 tender records.
- **Drawer Discrepancy Tolerance** = Absolute variance between `cash_drawer_counts` and `register_reconciliations` must not exceed $5.00 at session close.

## Session and Register Status Encodings

| Stored value | Meaning | Included in Shift Audit |
| --- | --- | --- |
| `OPEN` | Active register session currently processing sales transactions. | Yes |
| `CLOSED` | Balanced session finalized with completed cash count and reconciliation. | Yes |
| `RECONCILED` | Terminal totals validated against settled tender receipts. | Yes |
| `SUSPENDED` | Session temporarily halted during drawer count or terminal restart. | No |

## Reporting Caveats

- Through 2026-08-06 15:30:00, Store s07 contains 10 finalized `pos_s07_z_reports` covering 2026-08-01 through 2026-08-05; August 6 midday session remains unclosed.
- Ticket items (`pos_s07_ticket_items`) total 917 records at $3,945.25 gross ($4.30 average ticket item).
- Tender transactions (`pos_s07_tenders`) account for 412 records versus 425 ticket records due to unpaid splits or voids.
- Operating hours and shift assignments follow `America/Los_Angeles` local time; opening template starts at 05:30.