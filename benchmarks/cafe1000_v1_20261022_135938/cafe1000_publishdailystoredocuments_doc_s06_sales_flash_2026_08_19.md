# Store s06 Daily Sales Flash Reference

Operational tracking and reconciliations for Store 6 (`store_id = 6`, POS node `s06`) within the corporate network covering 2026-08-01 through 2026-08-19.

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rapid revenue readout aggregated across registers prior to final general ledger posting. |
| Z-Report | End-of-day register closure report stored in `pos_z_reports` and `pos_s06_z_reports`. |
| Void | Line item or whole ticket cancelled before tender settlement; logged in `receipt_voids` and `pos_voids_raw`. |
| Tender Reconciliation | Variance between register tender intake (`pos_s06_tenders`) and drawer counts (`register_reconciliations`). |

## Bespoke Metric Formulas

- **ZREL Net Sales**: SUM(`gross_amount` - `discount_amount`) from `pos_tickets_raw` (or daily view `zrel_net_sales`). Store 6 benchmark flash value is $1,147.75 across the 8-store comparison set (Store 1: $1,512.43, Store 2: $1,437.13, Store 3: $954.04, Store 4: $894.99, Store 5: $1,130.53, Store 6: $1,147.75, Store 7: $1,017.34, Store 8: $1,136.80).
- **Void Count**: COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw` per store day. Stored flash total for Store 6 is `0`.
- **Store 6 Gross Ticket Volume**: SUM(`ticket_amount`) in `pos_s06_tickets`, reaching $16,577.62 across 1,531 tickets (average ticket $10.83).
- **Store 6 Line Item Revenue**: SUM(`line_amount`) in `pos_s06_ticket_items`, totaling $17,064.40 across 3,776 lines (average line $4.52).

## Status and Record Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Released net sales from closed POS terminal sessions | Yes |
| `0` | Closed session void tally in flash summary tables | Yes |
| `36` | Completed Z-reports generated for Store 6 (`pos_s06_z_reports`) | Yes |
| `1478` | Settled tender records captured in `pos_s06_tenders` ($17,615.77) | Yes |

## Reporting Caveats

- Flash summary views `view_daily_sales_flash_summary_YYYY_MM_DD` contain exactly 8 rows per business date (store IDs 1 through 8).
- Store 6 operational POS data spans 2026-08-01 through 2026-08-18 for raw tickets, while live simulation state extends to 2026-08-19 15:30:00.
- POS sync errors (`pos_sync_errors`) across terminals hold 8 unmerged exception rows affecting terminal reconciliations.
- Offline and delivery reconciliations (`ext_dd_reconciliation_*` and `ext_ue_reconciliation_*`) reconcile on weekly Wednesdays (08-05, 08-12) and are empty for 2026-08-19.