# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report sales reconciliation status representing settled register net sales. |
| Flash Report | Daily revenue summary capturing register net sales and void activity across active stores. |
| Void Count | Sum of cancelled ticket items or voided transactions recorded prior to drawer close. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) FROM `pos_s04_z_reports` WHERE `status = 'ZREL'`; flash reading for Store 4 is $876.53 (network peers: Store 1 $1,342.92, Store 2 $1,707.57, Store 3 $965.74, Store 5 $1,136.66, Store 6 $1,173.29, Store 7 $825.50, Store 8 $1,059.35).
- **Total Void Count** = COUNT(`void_id`) FROM `receipt_voids`; daily control threshold is 0 (flash reports 0 voids across all stores 1 through 8).
- **Register Discrepancy** = SUM(`declared_amount` - `calculated_amount`) FROM `register_reconciliations`; balance tolerance threshold is $0.00.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register session closed, Z-report generated, sales released. | Yes |
| `VOID` | Cancelled line or ticket logged in `receipt_voids` or `pos_voids_raw`. | No |
| `OPEN` | Active register session lacking a finalized Z-report. | No |

## Reporting Caveats

- Store 4 flash sales of $876.53 and 0 voids represent register batch totals; do not aggregate raw `pos_s04_tickets` (1,434 rows, $15,318.95) or `pos_s04_tenders` (1,367 rows, $16,176.39) for daily flash figures.
- Operational table `pos_s04_z_reports` spans 34 records from 2026-08-01 to 2026-08-17; daily queries require explicit date slice filtering.
- Total enterprise void tracking spans 270 `receipt_voids` and 238 `pos_voids_raw`; store-level reporting must filter strictly by `store_id = 4`.
- The 324 enterprise rows in `register_reconciliations` cover 2026-08-01 through 2026-08-18 and must reconcile to zero variance against closed drawer counts.