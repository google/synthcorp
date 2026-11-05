# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue confirmed via POS terminal Z-report closure (`pos_z_reports`, `pos_s01_z_reports`), excluding sales tax and net of discounts. |
| Daily Sales Flash | Fast-polling daily summary (`daily_sales_summary`, `view_daily_sales_flash_summary_*`) published before ledger posting. |
| Register Session | POS terminal shift in `register_sessions` (180 total records across 18 registers) closed out by a Z-report reconciliation. |
| Void Count | Volume of cancelled items or tickets logged in `receipt_voids` (151 network rows) or `pos_voids_raw` (131 rows). |

## Metric Formulas and Thresholds

- **Store Daily ZREL Net Sales** = SUM(`pos_z_reports.net_sales`); yields $1,453.52 for Store 1 (`store_id = 1`) in the target flash record.
- **Network Flash Net Sales Total** = SUM(`zrel_net_sales`) across stores 1 through 8, totaling $8,815.75 ($1,453.52 + $1,418.65 + $873.50 + $947.49 + $955.50 + $1,043.62 + $1,222.26 + $901.21).
- **Store Flash Void Count** = COUNT(`receipt_voids.id`) per store-day; evaluated to 0 across all 8 reporting stores in the flash batch.
- **Register Reconciled Balance** = SUM(`register_reconciliations.closing_balance`) across 180 reconciliation records; compared against cash drawer counts to flag shift variances.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released; closed terminal shift batch in `pos_z_reports`. | Yes |
| `OPEN` | Active shift session in `register_sessions`; unposted sales. | No |
| `VOID` | Cancelled line or ticket in `receipt_voids`; zeroed amount. | No |
| `REFUND` | Processed customer refund (`refunds`: 16 rows, $72.00 gross). | Deducted |

## Reporting Caveats

- Store 1 flash revenue ($1,453.52) covers a single daily batch; full cumulative register history has 1,192 tickets totaling $11,752.59 in `pos_s01_tickets`.
- Flash void counts report 0 for all 8 stores, but cumulative network voids total 151 in `receipt_voids` and 131 in `pos_voids_raw`.
- Store s01 possesses 27 historical Z-reports (`pos_s01_z_reports`) spanning 2026-08-01 through 2026-08-09; 2026-08-10 numbers remain provisional until session close.
- Third-party delivery sales (`dd_orders` 580 rows, `ue_orders` 519 rows) reconcile via partner settlement lines and do not post under in-store register ZREL metrics.