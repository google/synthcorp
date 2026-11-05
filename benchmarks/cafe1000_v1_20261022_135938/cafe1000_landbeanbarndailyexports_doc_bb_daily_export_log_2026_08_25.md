# Bean Barn BarnTill Trading Audit and PayNorth Export Reference

Operational state as of 2026-08-25 17:00:00 across 6 Bean Barn stores (`bb_tbl_store`): 14,305 BarnTill tickets, 216 drawer audits, and 3 executed PayNorth pay runs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Point-of-sale transaction row in `bb_tbl_ticket` across stores BB01–BB06. |
| PayNorth Pay Run | Bi-weekly payroll processing batch recorded in `bbpay_pay_run`. |
| Drawer Audit | Cash reconciliation shift record stored in `bb_tbl_drawer_count`. |
| Backfill Exception | Processing failure captured in `wh_backfill_errors` during warehouse ingestion. |

## 2. Bespoke Metric Formulas and Thresholds

- **Ticket Line Gross** = SUM(`line_amount`) in `bb_tbl_ticket_line`; cumulative volume is 23,102 lines totaling $121,505.00 (average ticket line $5.26).
- **Tender Balance** = SUM(`tender_amount`) in `bb_tbl_ticket_tender`; cumulative volume is 13,563 tenders totaling $121,783.50 (average $8.98).
- **Drawer Audit Value** = SUM(`counted_amount`) in `bb_tbl_drawer_count`; cumulative count is 216 records totaling $114,000.00 (average $527.78).
- **PayNorth Run Cost** = SUM(`total_gross_pay`) in `bbpay_pay_run`; 3 completed runs total $103,917.00 (target threshold: $34,639.00 per run across 60 active employees).

## 3. Status and Operational Encodings

| Stored value | Meaning | Counts toward trading revenue |
| --- | --- | --- |
| `bb_tbl_ticket` | Completed POS ticket header (14,305 records) | Yes |
| `bb_tbl_ticket_tender` | Settled payment tender (13,563 records) | Yes |
| `bb_tbl_drawer_count` | End-of-shift drawer count (216 records) | No |
| `wh_backfill_errors` | Warehouse backfill ingestion error (6 records) | No |

## 4. Reporting Caveats

- Store export tables (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`) run strictly from 2026-08-15 through 2026-08-24; trading for 2026-08-25 is still open and unexported.
- `wh_backfill_queue` holds 126 queued tasks, with 6 unrecovered errors logged in `wh_backfill_errors` between 2026-08-16 and 2026-08-21.
- `bb_tbl_ticket` gross volume ($127,962.00 across 14,305 tickets) exceeds tender settlements ($121,783.50 across 13,563 tenders) by 742 untendered receipts.
- PayNorth payroll runs cover activity through 2026-08-21; 132 punches in `bbpay_timecard` remain unbatched for the open pay period.