# BarnTill Trading Audit Log & PayNorth Export Reference

Operational snapshot at 2026-08-20 17:00:00 across 6 Bean Barn stores (`bb_tbl_store`) and 6 terminals (`bb_tbl_terminal`).

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Register ticket stored in `bb_tbl_ticket`; 13,521 total lifetime rows. |
| Tender Settlement | Payment tender line in `bb_tbl_ticket_tender`; 12,779 transactions. |
| Drawer Count | Cash drawer audit record in `bb_tbl_drawer_count`; 156 sessions. |
| PayNorth Run | Payroll execution event in `bbpay_pay_run` covering 60 employees. |

## Bespoke Metric Formulas

- **Average Ticket Size** = SUM(`bb_tbl_ticket.total_amount`) ÷ COUNT(`bb_tbl_ticket.ticket_id`); baseline is $8.78 ($118,649.50 gross across 13,521 tickets).
- **Drawer Settlement Volume** = SUM(`bb_tbl_drawer_count.cash_amount`) ÷ COUNT(`bb_tbl_drawer_count.count_id`); baseline is $557.69 ($87,000.00 total across 156 records).
- **Average PayNorth Run Outlay** = SUM(`bbpay_pay_run.gross_amount`) ÷ COUNT(`bbpay_pay_run.pay_run_id`); baseline is $42,475.00 ($84,950.00 across 2 runs).
- **Staged Tender Yield** = SUM(`stg_bb_tenders.amount`) ÷ COUNT(`stg_bb_tenders.tender_id`); baseline is $11.76 ($8,752.50 across 744 transactions).

## Status and Category Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `bb_tbl_void_reason` | 4 distinct POS ticket void reason codes | Yes (Audit log) |
| `bb_tbl_comp_reason` | 4 item compensation classifications | Yes (Audit log) |
| `bbpay_earning_code` | 3 PayNorth earning types across 60 workers | Yes (Payroll base) |
| `bbpay_deduction_code` | 4 benefit and statutory payroll deduction types | Yes (Payroll base) |

## Reporting Caveats

- Export tables `bb_bb01_ticket_export` through `bb_bb06_ticket_export` cover 2026-08-15 to 2026-08-19 only (744 total tickets); transactions on 2026-08-20 have not exported.
- Table `bbpay_pay_run` contains exactly 2 cycles (2026-08-08 and 2026-08-15); pay for the current cycle is unfinalized.
- Tables `bb_tbl_ticket_discount`, `bb_tbl_modifier`, and `bb_tbl_inventory_count` contain 0 records; joins on these tables return empty sets.
- `bb_tbl_sys_audit` holds exactly 1 confirmed system audit record as of 2026-08-20 17:00:00.