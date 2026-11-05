# Bean Barn BarnTill Audit and PayNorth Export Reference

Operational timestamp: 2026-08-23 17:00:00. Total executed transactions: 2,564. Active footprint: 6 stores (`bb_tbl_store`) and 6 terminals (`bb_tbl_terminal`).

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill | Core POS platform managing 14,009 primary tickets in `bb_tbl_ticket`. |
| PayNorth | Payroll subsystem storing 60 profiles in `bbpay_employee` across 3 runs in `bbpay_pay_run`. |
| Drawer Count | Register reconciliation audit record in `bb_tbl_drawer_count` (192 rows, $103,200.00). |
| Store Export | Automated terminal settlement extract spanning `bb_bb01_tender_export` through `bb_bb06_tender_export`. |

## Bespoke Metric Formulas

- **BarnTill Average Ticket** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `bb_tbl_ticket`; currently $8.88 ($124,453.00 across 14,009 tickets).
- **PayNorth Pay Run Average** = SUM(`gross_pay`) ÷ COUNT(`pay_run_id`) from `bbpay_pay_run`; currently $34,639.00 ($103,917.00 across 3 runs).
- **Drawer Balance Mean** = SUM(`drawer_amount`) ÷ COUNT(`drawer_id`) from `bb_tbl_drawer_count`; baseline is $537.50 across 192 sessions.
- **Ticket Item Depth** = COUNT(`ticket_line_id`) ÷ COUNT(`ticket_id`) using `bb_tbl_ticket_line` and `bb_tbl_ticket`; 1.61 lines/ticket (22,585 lines ÷ 14,009 tickets).

## Status and Category Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `bb01`–`bb06` | Active store identifiers mapped in `bb_store_to_store_xref`. | Yes |
| `POSTED` | Finalized PayNorth payroll cycles in `bbpay_pay_run` (3 runs, 2026-08-08 to 2026-08-21). | Yes |
| `MIGRATED_BAK` | Legacy migration backup in `bb_tbl_ticket_migrated_bak_20260822` (13,551 tickets, $119,380.50). | No |
| `QUEUE_ERR` | Failed pipeline operations in `wh_backfill_errors` (6 records, 2026-08-16 to 2026-08-21). | No |

## Reporting Caveats

- PayNorth exports in `bbpay_pay_run` cover 2026-08-08 to 2026-08-21; trading as of 2026-08-23 17:00:00 is unposted.
- Store export logs (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`) cover trading between 2026-08-15 and 2026-08-22 only.
- Backfill queue contains 126 unresolved jobs in `wh_backfill_queue` and 6 logged failures in `wh_backfill_errors`.
- Staging records in `stg_bb_tickets` represent 1,238 tickets ($13,674.24) and must not be double-counted against `bb_tbl_ticket`.