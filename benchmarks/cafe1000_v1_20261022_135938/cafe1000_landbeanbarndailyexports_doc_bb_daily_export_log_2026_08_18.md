# Bean Barn BarnTill Trading Audit Log & PayNorth Export Reference

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Point-of-sale record in `bb_tbl_ticket` across 6 stores (`bb_tbl_store`) and 6 terminals (`bb_tbl_terminal`). |
| Store Export Batch | Daily sync partition (`bb_bb01` through `bb_bb06`) capturing ticket, tender, and inventory files for 2026-08-15 to 2026-08-17. |
| Drawer Reconciliation | Cash settlement record in `bb_tbl_drawer_count` tracking register drawer closing audits. |
| PayNorth Run | Bi-weekly payroll processing batch recorded in `bbpay_pay_run` for corporate and store staff. |

## Bespoke Metrics & Thresholds

- **Exported Ticket Net Volume** = COUNT(`ticket_id`) from `stg_bb_tickets`; totals 444 tickets for $4,921.63 (average $11.08 per ticket) across export files `bb_bb01_ticket_export` through `bb_bb06_ticket_export`.
- **Exported Tender Gross** = SUM(`amount`) across `stg_bb_tenders`; resolves to $5,278.00 across 444 tenders (matching $1,051.50 in bb01, $802.50 in bb02, $665.00 in bb03, $807.50 in bb04, $957.00 in bb05, and $994.50 in bb06).
- **Payroll Disbursement Run Average** = SUM(`gross_pay`) ÷ COUNT(`pay_run_id`) in `bbpay_pay_run`; yields $42,475.00 per run across 2 runs ($84,950.00 total) covering 60 employees in `bbpay_employee`.
- **Drawer Settlement Average** = SUM(`closing_amount`) ÷ COUNT(`drawer_id`) in `bb_tbl_drawer_count`; yields $577.27 per count across 132 recorded shifts ($76,200.00 total).

## Reporting Caveats

- Export staging covers trading dates 2026-08-15 through 2026-08-17; transactions executed on 2026-08-18 prior to the 17:00:00 simulation cutoff remain in `bb_tbl_ticket` (13,195 total rows, $114,767.50) pending the next batch.
- PayNorth exports hold 2 executed pay runs (`bbpay_pay_run`: 2 rows) and 48 timecards (`bbpay_timecard`), but zero line-item vouchers (`bbpay_pay_stub`: 0 rows, `bbpay_earning`: 0 rows).
- Inventory exports (`bb_bb01_inventory_export` through `bb_bb06_inventory_export`) contain exactly 180 rows each (1,080 rows total), while in-store physical audits (`bb_tbl_inventory_count`) report 0 rows.
- Identity resolution mapped 120 potential duplicate candidates (`bb_customer_dedupe_candidates`) into 100 resolved entries in `bb_tbl_customer_merge_map` against 2,400 raw accounts (`bb_tbl_customer`).