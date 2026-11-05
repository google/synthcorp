# Bean Barn BarnTill Trading Audit and PayNorth Export Reference

Operational status as of 2026-08-26 17:00:00 across 6 Bean Barn locations (`bb_tbl_store`), 6 POS terminals (`bb_tbl_terminal`), and 18 cashiers (`bb_tbl_cashier`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Point-of-sale order record stored in `bb_tbl_ticket` (14,475 rows total). |
| Tender Transaction | Settlement tender entry in `bb_tbl_ticket_tender` (13,733 rows total). |
| PayNorth Pay Run | Bi-weekly payroll processing batch recorded in `bbpay_pay_run` (3 runs completed). |
| Drawer Reconciliation | Cash count record in `bb_tbl_drawer_count` tracking drawer reconciliation sessions. |

## 2. Bespoke Metric Formulas & Thresholds

- **Gross Ticket Sales** = SUM(`bb_tbl_ticket.total_amount`); audit baseline is $130,073.00 across 14,475 tickets (average ticket $8.99).
- **Captured Tender Volume** = SUM(`bb_tbl_ticket_tender.tender_amount`); audited at $123,894.50 across 13,733 tenders (average $9.02).
- **Drawer Balancing Total** = SUM(`bb_tbl_drawer_count.cash_amount`); audited at $119,400.00 across 228 drawer sessions (average $523.68).
- **PayNorth Export Gross** = SUM(`bbpay_pay_run.total_gross`); audited at $103,917.00 across 3 pay runs (average $34,639.00).

## 3. Status and Entity Encodings

| Stored value | Meaning | Counts toward audit |
| --- | --- | --- |
| `bb_tbl_sys_audit` | System trading audit control record (1 row). | Yes |
| `bb_tbl_sys_config` | System parameters for register pipelines (5 rows). | No |
| `wh_backfill_queue` | Queued historical sync batches (126 rows, 2026-07-18 to 2026-08-21). | Yes |
| `wh_backfill_errors` | Unresolved data pipeline exceptions (6 rows, 2026-08-16 to 2026-08-21). | No |

## 4. Reporting Caveats

- Store ticket export tables (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`) cover 2026-08-15 through 2026-08-25; trading events on 2026-08-26 post-17:00:00 require the next scheduled export run.
- `bbpay_timecard` holds 144 records and `bbpay_pay_stub` holds 60 records for 60 active employees (`bbpay_employee`), with zero deduction records populated (`bbpay_deduction` = 0).
- The migration snapshot `bb_tbl_ticket_migrated_bak_20260822` holds 13,551 tickets ($119,380.50); delta increments of 924 tickets reflect trades finalized since 2026-08-22.
- Staging table `stg_bb_tickets` captures 1,705 tickets ($18,830.41) and 1,705 tenders ($20,194.00), tracking 132 shift intervals in `stg_bb_shifts`.