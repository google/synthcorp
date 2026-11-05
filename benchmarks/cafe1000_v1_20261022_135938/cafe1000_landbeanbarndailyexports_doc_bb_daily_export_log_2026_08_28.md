# Bean Barn BarnTill Audit & PayNorth Export Reference

Operational state at 2026-08-28 17:00:00 across 6 Bean Barn stores (`bb_tbl_store`), 6 terminals (`bb_tbl_terminal`), and 60 PayNorth employees (`bbpay_employee`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Register sale in `bb_tbl_ticket` across stores `bb01`–`bb06`. |
| Drawer Count | Terminal cash reconciliation row in `bb_tbl_drawer_count`. |
| Pay Run | Payroll disbursement cycle recorded in `bbpay_pay_run`. |
| Timecard | Shift attendance header in `bbpay_timecard` (168 rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **Drawer Audit Total** = SUM(`drawer_amount`) from `bb_tbl_drawer_count`; baseline volume is 252 counts totaling $130,200.00 (avg $516.67).
- **Ticket Tender Fulfillment** = SUM(`tender_amount`) from `bb_tbl_ticket_tender` ($127,616.00 across 14,058 rows) ÷ SUM(`ticket_amount`) from `bb_tbl_ticket` ($133,794.50 across 14,800 rows).
- **Store Export Batch Volume** = SUM(`bb_bb01_ticket_export` through `bb_bb06_ticket_export`); exactly 2,023 tickets totaling $24,040.00 matches `stg_bb_tenders`.
- **PayNorth Gross Outlay** = SUM(`total_gross`) from `bbpay_pay_run`; 4 runs executed between 2026-08-08 and 2026-08-28 totaling $120,637.00 (avg $30,159.25).

## 3. Status Code & Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `bb_tbl_void_reason` | 4 distinct transaction void authorization codes. | No |
| `bb_tbl_comp_reason` | 4 distinct promotional comp concession codes. | No |
| `bbpay_earning_code` | 3 payroll earning categories (e.g. regular, OT). | Yes (labor expense) |
| `bbpay_deduction_code` | 4 statutory and benefit deduction types. | Yes (net payroll) |

## 4. Reporting Caveats

- Store export tables (`bb_bb01` through `bb_bb06`) cover 2026-08-15 through 2026-08-27; trading on 2026-08-28 remains unbatched at 17:00:00.
- `bb_tbl_shift` (420 rows) exceeds `bb_tbl_drawer` (252 rows); multi-cashier shift rotations do not trigger drawer drops.
- `bbpay_earning` and `bbpay_deduction` contain 0 rows; calculations reside directly in `bbpay_pay_stub` (120 rows).
- Corporate `payroll_runs` ($125,742.75 on 2026-08-28) is separate from PayNorth's $120,637.00 run series.