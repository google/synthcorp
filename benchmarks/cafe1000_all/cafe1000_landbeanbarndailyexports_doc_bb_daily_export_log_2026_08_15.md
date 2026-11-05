# Bean Barn BarnTill Audit & PayNorth Export Reference

Operational state at snapshot `2026-08-15 17:00:00` across 6 stores (`bb_tbl_store`) and 6 active terminals (`bb_tbl_terminal`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Individual POS transaction record in `bb_tbl_ticket` (12,730 total rows). |
| Drawer Count | Cash audit checkpoint record in `bb_tbl_drawer_count` (96 total rows). |
| PayNorth Run | Payroll batch execution record in `bbpay_pay_run` spanning active store employees. |
| Store Cross-Ref | Identifier alignment entity stored in `bb_store_to_store_xref` (6 mappings). |

## 2. Bespoke Metrics

- **Gross POS Ticket Sales** = SUM(`bb_tbl_ticket.total_amount`); totals $109,280.50 across 12,730 rows (mean $8.58).
- **Tendered Revenue** = SUM(`bb_tbl_ticket_tender.tender_amount`); totals $103,102.00 across 11,988 records (mean $8.60).
- **PayNorth Payroll Volume** = SUM(`bbpay_pay_run.gross_amount`); totals $84,950.00 across 2 runs (window 2026-08-08 to 2026-08-15, mean $42,475.00).
- **Cash Drawer Audit Base** = SUM(`bb_tbl_drawer_count.closing_amount`); totals $60,000.00 across 96 drawer sessions (mean $625.00).

## 3. Status and Process Encodings

| Stored entity / state | Meaning | Included in reporting |
| --- | --- | --- |
| `bbpay_pay_run` (2) | Finalized payroll exports for 60 employees | Yes |
| `bb_tbl_shift` (264) | Shift sessions across 18 cashiers (`bb_tbl_cashier`) | Yes |
| `bb_tbl_sys_audit` (1) | System operational log entry | No |
| `bb_bb01`–`bb_bb06` export tables | Per-store ticket/tender staging queues (0 rows) | No |

## 4. Reporting Caveats

- Store export buffers `bb_bb01_ticket_export` through `bb_bb06_ticket_export` contain 0 rows; extracts rely on primary `bb_tbl_ticket` tables.
- `bb_tbl_ticket_discount` has 0 rows; discount deductions do not record to a separate transactional discount ledger.
- `bbpay_timecard_punch` has 0 rows; PayNorth payroll aggregates pull directly from 12 `bbpay_timecard` records.
- Line totals from `bb_tbl_ticket_line` ($108,737.00, 20,414 rows) reflect an unadjusted -$543.50 variance to gross tickets ($109,280.50).