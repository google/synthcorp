# Bean Barn BarnTill Trading & PayNorth Export Reference

Operational status as of 2026-08-22 17:00:00 across 6 Bean Barn locations (`bb_tbl_store` = 6, `bb_store_to_store_xref` = 6). Total executed transactions: 2,457.

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Point-of-sale order header in `bb_tbl_ticket` (13,838 total historical rows, $122,432.50 gross). |
| Drawer Count | Cash drawer balancing record in `bb_tbl_drawer_count` (180 rows, $97,800.00). |
| PayNorth Run | Pay run batch in `bbpay_pay_run` (3 batches, $103,917.00 across 60 pay stubs in `bbpay_pay_stub`). |
| Backfill Queue | Data warehouse sync ledger in `wh_backfill_queue` (126 entries; 6 in `wh_backfill_errors`). |

## Bespoke Metric Formulas & Thresholds

- **Ticket Line Average**: SUM(`bb_tbl_ticket_line.line_amount`) ÷ COUNT(`bb_tbl_ticket_line.ticket_line_id`). Global baseline is $5.28 across 22,309 records ($117,738.25 total).
- **Tender Coverage Ratio**: SUM(`bb_tbl_ticket_tender.tender_amount`) ÷ SUM(`bb_tbl_ticket.ticket_amount`). Across 13,096 tender rows ($116,254.00) vs 13,838 ticket rows, standard ratio baseline is 0.9495.
- **PayNorth Pay Run Mean**: SUM(`bbpay_pay_run.total_gross_pay`) ÷ COUNT(`bbpay_pay_run.pay_run_id`). Fixed benchmark is $34,639.00 per completed run.
- **Drawer Balancing Variance**: Difference between expected cash and `bb_tbl_drawer_count.counted_amount`. Mean counted drawer is $543.33 across 180 audits.

## Status Encodings & Store Exports

Export feeds for stores BB01–BB06 covering trading dates 2026-08-15 to 2026-08-21:

| Feed / Status | Records | Gross Export | Stored Scope |
| --- | --- | --- | --- |
| `bb_bb01_ticket_export` / `tender` | 196 | $2,270.00 | Confirmed sales for Store BB01 |
| `bb_bb02_ticket_export` / `tender` | 160 | $1,892.00 | Confirmed sales for Store BB02 |
| `bb_bb03_ticket_export` / `tender` | 177 | $2,044.00 | Confirmed sales for Store BB03 |
| `bb_bb04_ticket_export` / `tender` | 189 | $2,234.00 | Confirmed sales for Store BB04 |
| `bb_bb05_ticket_export` / `tender` | 188 | $2,248.50 | Confirmed sales for Store BB05 |
| `bb_bb06_ticket_export` / `tender` | 167 | $2,027.50 | Confirmed sales for Store BB06 |

Inventory exports (`bb_bb01` through `bb_bb06`) contain exactly 420 rows per store.

## Reporting Caveats

- Migration snapshot `bb_tbl_ticket_migrated_bak_20260822` holds 13,551 tickets ($119,380.50); do not join directly with live `bb_tbl_ticket` to avoid duplicate ticket keys.
- Deduplication mapping table `bb_tbl_customer_merge_map` resolves 100 merged IDs out of 120 candidates evaluated in `bb_customer_dedupe_decisions`.
- `wh_backfill_errors` holds 6 failed extraction tasks logged between 2026-08-16 and 2026-08-21; exclude these error IDs when reconciling `wh_backfill_queue` (126 rows).
- PayNorth payroll records span 60 employees (`bbpay_employee`), 96 timecards (`bbpay_timecard`), and 60 tax withholdings (`bbpay_tax_withholding`), operating on a distinct payroll cycle from unified staging tables.