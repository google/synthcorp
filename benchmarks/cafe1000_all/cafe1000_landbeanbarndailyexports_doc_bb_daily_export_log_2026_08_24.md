# Bean Barn BarnTill Trading Audit and PayNorth Export Reference

Snapshot at 2026-08-24 17:00:00 across 6 stores (`bb_tbl_store`), 6 terminals (`bb_tbl_terminal`), and 18 cashiers (`bb_tbl_cashier`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill POS | Store terminal engine holding 14,156 tickets (`bb_tbl_ticket`) and 22,832 lines (`bb_tbl_ticket_line`). |
| PayNorth (`bbpay`) | Payroll subsystem managing 60 employee profiles (`bbpay_employee`) across 3 pay runs. |
| Store Export | Terminal data extracts (`bb_bb01` through `bb_bb06`) covering sales from 2026-08-15 to 2026-08-23. |
| Drawer Count | Cash drawer balancing record stored in `bb_tbl_drawer_count` (204 sessions, $108,600.00 total). |

## 2. Metric Formulas and Thresholds

- **Ticket Average** = SUM(`total_amount`) ÷ COUNT(`id`) in `bb_tbl_ticket`; BarnTill baseline is $8.92 ($126,218.00 across 14,156 tickets).
- **Tender Volume** = SUM(`amount`) in `bb_tbl_ticket_tender`; totals $120,039.50 across 13,414 records ($8.95 average).
- **PayNorth Run Gross** = SUM(`gross_amount`) in `bbpay_pay_run`; totals $103,917.00 across 3 pay runs ($34,639.00 average).
- **Backfill Error Rate** = COUNT(`wh_backfill_errors`) ÷ COUNT(`wh_backfill_queue`); exactly 6 failed tasks out of 126 queued (4.76%).

## 3. Status and Classification Encodings

| Stored value | Meaning | Counts toward exports |
| --- | --- | --- |
| `ZREL` | Zero-value promotional release / member tier audit scan (`member_zrel_count_2026_08_24`). | No |
| `ACTIVE` | Standard operating register shift (`bb_tbl_shift`) or active employee profile. | Yes |
| `VOID` | Cancelled line or ticket mapped to `bb_tbl_void_reason` (4 reason categories). | No |
| `COMP` | Complimentary item discount mapped to `bb_tbl_comp_reason` (4 reason categories). | No |

## 4. Reporting Caveats

- Export feeds `bb_bb01_ticket_export` through `bb_bb06_ticket_export` stop at 2026-08-23; trading for 2026-08-24 is unexported at 17:00:00.
- Migration snapshot `bb_tbl_ticket_migrated_bak_20260822` froze 13,551 tickets ($119,380.50); 605 incremental tickets exist in `bb_tbl_ticket`.
- All 6 backfill errors logged in `wh_backfill_errors` occurred between 2026-08-16 and 2026-08-21 and remain unposted.
- Staging table `stg_bb_tickets` captures only 1,409 tickets ($15,558.24) and 1,409 tenders ($16,685.00), representing an unmerged batch.