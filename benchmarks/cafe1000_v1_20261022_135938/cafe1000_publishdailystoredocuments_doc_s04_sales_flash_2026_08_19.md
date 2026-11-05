# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release indicator representing settled register net revenue. |
| Daily Sales Flash | Daily store-level operational summary derived from POS tickets, tenders, and Z-reports. |
| Ticket Void | An item or ticket nullified prior to or during checkout; tracked in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | End-of-day register balancing recorded in `register_reconciliations` (342 total rows). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` aggregated by `store_id`; for Store s04 (`store_id = 4`), the flash value is exactly $894.99 (across stores 1–8: s01 $1,512.43, s02 $1,437.13, s03 $954.04, s04 $894.99, s05 $1,130.53, s06 $1,147.75, s07 $1,017.34, s08 $1,136.80).
- **Total Void Count** = `COUNT(void_count)` from POS audit logs; reports 0 across all 8 flash stores for the reporting slice, against 286 total rows in `receipt_voids` and 253 in `pos_voids_raw`.
- **Z-Report Tender Alignment** = `SUM(pos_s04_tenders.amount)` ($17,127.43 across 1,437 tenders) compared against `pos_s04_tickets` ($16,227.48 across 1,506 tickets).

## Status Encodings

| Stored Value | Meaning | Counts toward Net Sales |
| --- | --- | --- |
| `ZREL` | Finalized and released Z-report sales total. | Yes |
| `COMP` | Manager complimentary transaction from `int_voids_and_comps` (80 rows, $0.00). | No |
| `VOID` | Cancelled line or ticket from `receipt_voids` (286 rows). | No |
| `REFUND` | Settled return from `refunds` (32 rows, $168.00 total, average $5.25). | No |

## Reporting Caveats

- Store s04 cumulative raw POS activity covers 1,506 tickets ($16,227.48), 3,714 ticket items ($16,715.20), and 36 Z-reports between 2026-08-01 and 2026-08-18.
- Flash reporting isolates store-day snapshots; `view_daily_sales_flash_summary_2026_08_19` contains 8 rows covering active locations s01 through s08.
- Shift cash discrepancies are excluded from ZREL net sales and isolated in `int_cash_variances` (198 rows, gross -$23.00).