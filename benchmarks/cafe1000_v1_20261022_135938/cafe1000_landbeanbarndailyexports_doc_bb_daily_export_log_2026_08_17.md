# Bean Barn BarnTill Trading & PayNorth Export Reference

Operational state through 2026-08-17 17:00:00 across 6 Bean Barn stores (`bb_tbl_store`), 18 terminals, and 18 cashiers.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `BarnTill Ticket` | One `bb_tbl_ticket` record (13,044 total, $113,046.00 gross). |
| `Tender Export` | Store-level settlement export batch (`bb_bb01_tender_export` through `bb_bb06_tender_export`). |
| `Drawer Count` | Cash drawer balancing record in `bb_tbl_drawer_count` (120 records, $70,800.00 total). |
| `PayNorth Pay Run` | Bi-weekly payroll run logged in `bbpay_pay_run` (2 completed runs, $84,950.00 total). |

## 2. Bespoke Metrics & Thresholds

- **Ticket Average** = SUM(`bb_tbl_ticket.gross_amount`) ÷ COUNT(`bb_tbl_ticket.id`). Ground-truth average ticket is $8.67 across 13,044 tickets.
- **Tender Realization Rate** = SUM(`bb_tbl_ticket_tender.tender_amount`) ÷ SUM(`bb_tbl_ticket.gross_amount`). 12,302 tender lines yield $106,867.50 against $113,046.00 gross.
- **PayNorth Run Average** = SUM(`bbpay_pay_run.amount`) ÷ COUNT(`bbpay_pay_run.id`). Averages $42,475.00 across 2 runs (2026-08-08 and 2026-08-15).
- **Drawer Balancing Target** = SUM(`bb_tbl_drawer_count.counted_amount`) ÷ COUNT(`bb_tbl_drawer_count.id`). Stored baseline averages $590.00 across 120 drawer audits.

## 3. Store Export Status Encodings

| Stored Export Table | Store Identifier | Exported Tickets | Exported Tenders | Gross Value | Confirmed Status |
| --- | --- | --- | --- | --- | --- |
| `bb_bb01_ticket_export` | BB01 | 65 | 65 | $769.00 | Exported (Counts) |
| `bb_bb02_ticket_export` | BB02 | 46 | 46 | $536.00 | Exported (Counts) |
| `bb_bb03_ticket_export` | BB03 | 43 | 43 | $479.50 | Exported (Counts) |
| `bb_bb04_ticket_export` | BB04 | 50 | 50 | $558.00 | Exported (Counts) |
| `bb_bb05_ticket_export` | BB05 | 56 | 56 | $670.00 | Exported (Counts) |
| `bb_bb06_ticket_export` | BB06 | 53 | 53 | $670.00 | Exported (Counts) |

## 4. Reporting Caveats

- `bb_tbl_shift` contains 288 shift records, but staging tables (`stg_bb_shifts`) capture only 24 shifts for the 2026-08-15 to 2026-08-16 window.
- Store inventory exports (`bb_bb01_inventory_export` through `bb_bb06_inventory_export`) contain exactly 120 lines per location, despite `bb_tbl_inventory_count` having 0 raw count entries.
- PayNorth exports reflect 60 employees in `bbpay_employee` and 36 timecards in `bbpay_timecard`, with 0 records in `bbpay_timecard_punch`.
- System audit holds exactly 1 event row in `bb_tbl_sys_audit`; do not inner join POS sync logs on `pos_sync_errors` (8 rows) expecting complete 1:1 cross-system trace.