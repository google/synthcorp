# Store s03 Shift Handover Note

Midday operational summary for store `s03` as of simulation timestamp 2026-08-23 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed terminal period tracked in `register_sessions` (420 total rows enterprise-wide). |
| Z-Report | Final end-of-day register balancing report in `pos_s03_z_reports` (44 rows) or enterprise `pos_z_reports`. |
| Midday Handover | Shift transitional reconciliation between morning template `05:30` and midday/afternoon template `13:00`. |
| Drawer Count | Cash drawer audit logged in `cash_drawer_counts` (414 rows) and balanced via `register_reconciliations` (414 rows). |

## Bespoke Metrics & Thresholds

- **Store s03 POS Ticket Average**: SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`) = $11.17 ($19,946.82 gross across 1,785 tickets, 2026-08-01 to 2026-08-22).
- **Store s03 Item Revenue per Line**: SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`) = $4.51 ($20,513.00 gross across 4,546 lines).
- **Store s03 Tender Average**: SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`) = $12.30 ($21,124.11 gross across 1,718 tenders).
- **Cash Variance Threshold**: Calculated in `int_cash_variances` (270 rows, total $-34.00, average ticket $-0.13); handover alert triggers if net variance deviates from $0.00.

## Encodings & System States

| Stored Value | Meaning | Counts Toward Daily POS Sales |
| --- | --- | --- |
| `pos_s03_tickets` | Store s03 register sales tickets (1,785 rows, $19,946.82). | Yes |
| `pos_s03_tenders` | Store s03 settled register tenders (1,718 rows, $21,124.11). | Yes |
| `pos_s03_z_reports` | Store s03 register Z-readings (44 completed reports). | Yes |
| `receipt_voids` | Cancelled or voided transactions enterprise-wide (345 rows). | No |
| `refunds` | Processed customer refunds (40 rows, $264.00 total). | No |

## Staffing & Midday Caveats

- Shift coverage operates under 9 templates ranging from `05:30` to `13:00`; midday handover balances staffing from 1,404 assignments and 1,404 time punches.
- Store `s03` POS export batch sync errors (`pos_sync_errors`, 11 rows enterprise-wide) must be verified before closing the midday drawer reconciliation.
- Unreconciled tip pool allocations must balance against `tip_pools` (184 records totaling $31,447.10, averaging $170.91 per pool).
- In-flight register sessions on 2026-08-23 post preliminary counts; final Z-reports close out in the subsequent business date batch.