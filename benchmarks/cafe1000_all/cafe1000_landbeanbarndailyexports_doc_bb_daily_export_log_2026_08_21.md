# BarnTill Trading Audit & PayNorth Export Confirmation (2026-08-21 17:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill | Legacy POS operational across 6 stores (`bb_tbl_store`), logging tickets, tenders, and drawer sessions. |
| PayNorth (`bbpay`) | Payroll processor handling pay runs (`bbpay_pay_run`), stubs, and employee timecards. |
| Drawer Count | Cash balancing log in `bb_tbl_drawer_count` totaling $92,400.00 across 168 sessions. |
| Export Batch | Staged store POS extracts (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`). |

## Bespoke Metrics & Formulas

- **BarnTill Export Gross**: SUM(`total_amount`) in `stg_bb_tickets` equals $10,146.75 across 921 tickets (average ticket $11.02).
- **Export Tender Variance**: SUM(`tender_amount`) in `stg_bb_tenders` ($10,881.50, 921 records) minus `stg_bb_tickets` ($10,146.75) equals $734.75.
- **Drawer Session Match**: COUNT(`drawer_id`) in `bb_tbl_drawer_count` (168 records, $92,400.00, $550.00 average) against 168 records in `bb_tbl_drawer`.
- **PayNorth Pay Run Average**: SUM(`gross_pay`) ÷ COUNT(`pay_run_id`) in `bbpay_pay_run` equals $34,639.00 ($103,917.00 across 3 pay runs).

## Status Code & Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `bb_tbl_void_reason` | Registered POS void categories (4 codes). | Excluded from gross sales |
| `bb_tbl_comp_reason` | Registered comp allowance types (4 codes). | Tracked in comps log |
| `bbpay_earning_code` | Compensation categories in `bbpay_earning_code` (3 codes). | Included in gross pay |
| `bbpay_deduction_code` | Payroll deduction classifications (4 codes). | Deducted from net pay |

## Reporting Caveats

- Store export tables (`bb_bb01` to `bb_bb06`) span 2026-08-15 to 2026-08-20, aggregating to 921 staged tickets.
- PayNorth spans 2026-08-08 to 2026-08-21 across 3 pay runs, 60 employees (`bbpay_employee`), and 84 timecards (`bbpay_timecard`).
- `pos_sync_errors` logs 10 synchronization error rows at the execution cutoff of 2026-08-21 17:00:00.
- Daily flash audits for 2026-08-21 rely on `view_daily_sales_flash_summary_2026_08_21` (8 rows) alongside single-row views (`void_count_2026_08_21`, `gc_reload_count_2026_08_21`).