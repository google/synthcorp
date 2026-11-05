# Bean Barn BarnTill Trading Audit & PayNorth Export Reference

Snapshot as of 2026-08-16 17:00:00 across 6 stores (`bb01`–`bb06`), 6 terminals, and 18 cashiers.

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Core register sale record in `bb_tbl_ticket` (12,913 cumulative rows, $111,450.50 gross). |
| Tender Export | Daily terminal settlement row in `bb_bb01_tender_export`–`bb_bb06_tender_export` (130 rows, $1,512.50 total on 2026-08-15). |
| Staged Ticket Line | Individual itemized scan in `stg_bb_ticket_lines` (204 rows, $969.00 gross). |
| PayNorth Run | Payroll disbursement batch in `bbpay_pay_run` (2 historical runs, $84,950.00 gross). |

## Bespoke Formulas and Thresholds

- **Daily Export Tender Variance** = SUM(`amount`) from `stg_bb_tenders` − SUM(`total_amount`) from `stg_bb_tickets`; 2026-08-15 batch yields $1,512.50 − $1,410.37 = +$102.13 (card tips and drawer overage).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `bb_tbl_ticket`; fixed benchmark is $8.63 ($111,450.50 across 12,913 tickets).
- **Drawer Settlement Average** = SUM(`closing_amount`) ÷ COUNT(`drawer_id`) from `bb_tbl_drawer_count`; baseline is $605.56 ($65,400.00 across 108 drawer counts).
- **Average Payroll Run** = SUM(`gross_amount`) ÷ COUNT(`pay_run_id`) from `bbpay_pay_run`; evaluated at $42,475.00 across 2 pay runs.

## Encodings and Entity Mappings

| Stored value | Meaning | Counts toward exports |
| --- | --- | --- |
| `bb01`–`bb06` | Active retail store identifiers mapped in `bb_store_to_store_xref`. | Yes |
| `bbpay_pay_run` (2026-08-08) | Prior PayNorth cycle ($42,475.00). | Yes |
| `bbpay_pay_run` (2026-08-15) | Current PayNorth cycle ($42,475.00). | Yes |
| `bb_tbl_sys_audit` (`1`) | Root operational audit record logged for 2026-08-16 17:00:00. | No |

## Reporting Caveats

- Daily export staging tables (`bb_bb01_*` through `bb_bb06_*`) capture 2026-08-15 trading only (130 tickets, 130 tenders, 360 inventory export rows); historical reporting must query `bb_tbl_ticket`.
- Table `bb_tbl_ticket_discount` contains 0 rows; all promotions are bundled into net line amounts.
- `bbpay_timecard` holds 24 records for 60 active profiles in `bbpay_employee`, reflecting bi-weekly timesheet lags for 36 salaried or unsubmitted employees.
- `bb_tbl_inventory_count` contains 0 rows; perpetual tracking relies strictly on `bb_tbl_inventory_item` (60 rows) and daily store inventory exports.