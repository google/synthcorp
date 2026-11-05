# Bean Barn BarnTill Audit Log & PayNorth Export Reference

Operational snapshot at 2026-08-27 17:00:00 covering 6 BarnTill stores (`bb_tbl_store`), 6 terminals (`bb_tbl_terminal`), and PayNorth payroll integration.

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Point-of-sale record in `bb_tbl_ticket`; 14,623 total transactions logged. |
| PayNorth Export | Station batch exports (`bb_bb01_*` to `bb_bb06_*`) mapped via `bb_store_to_store_xref`. |
| Drawer Reconciliation | Cash count logged in `bb_tbl_drawer_count` linked to `bb_tbl_shift`. |
| Pay Run | Processed disbursement cycle in `bbpay_pay_run` for `bbpay_employee` records. |

## 2. Bespoke Metrics

- **Tender Gross Revenue** = SUM(`amount`) in `bb_tbl_ticket_tender`; 13,881 records totaling $125,629.50 (average $9.05).
- **Ticket Line Subtotal** = SUM(`line_amount`) in `bb_tbl_ticket_line`; 23,660 records totaling $124,155.50 (average $5.25).
- **PayNorth Pay Run Total** = SUM(`gross_pay`) in `bbpay_pay_run`; 3 runs totaling $103,917.00 (average $34,639.00).
- **Cash Drawer Declared** = SUM(`declared_amount`) in `bb_tbl_drawer_count`; 240 counts totaling $124,800.00 (average $520.00).

## 3. Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Loyalty clearance marker verified in `view_member_zrel_count_2026_08_27`. | Yes |
| `VOID` | Ticket cancellation registered under `bb_tbl_void_reason` (4 distinct codes). | No |
| `COMP` | Item discount deduction registered under `bb_tbl_comp_reason` (4 distinct codes). | No |
| `POSTED` | Confirmed PayNorth disbursement cycle in `bbpay_pay_run` (3 completed runs). | Yes |

## 4. Reporting Caveats

- Export tables `bb_bb01_ticket_export` through `bb_bb06_ticket_export` span 2026-08-15 to 2026-08-26; 2026-08-27 trading remains in raw tables.
- Staging table `stg_bb_tickets` reflects 1,875 tickets ($20,798.83) pending full warehouse synchronization with `bb_tbl_ticket` (14,623 rows, $131,808.00).
- Exactly 1 system event is registered in `bb_tbl_sys_audit` as of 2026-08-27 17:00:00.
- PayNorth exports track 60 employees (`bbpay_employee`) across 156 timecards (`bbpay_timecard`); unapproved cards do not generate pay lines.