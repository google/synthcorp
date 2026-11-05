# Store s05 Daily Sales Flash Reference

Operational flash metrics and reconciliation baselines for Store s05 (`store_id = 5`) and network peers (stores 1–8).

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized on completed register tickets matching Z-report close totals. |
| Flash Report | Same-day summary pulled prior to final GL settlement (`view_daily_sales_flash_summary_*`). |
| POS Void | Item or ticket cancelled before tender execution; logged in `receipt_voids` / `pos_voids_raw`. |
| Register Reconciliation | Daily shift balancing between physical drawer count and register session net receipts. |

## Bespoke Metric Formulas

- **Store s05 Flash Net Sales**: SUM(`zrel_net_sales`) for `store_id = 5` = $1,071.85 (benchmark total across stores 1–8: $10,486.80).
- **Void Count**: COUNT(`void_count`) = 0 for Store s05 (all 8 stores reported 0 void count in the flash window).
- **Register Discrepancy**: SUM(`drawer_amount`) − SUM(`expected_amount`) from `cash_drawer_counts` and `register_reconciliations` (486 rows, 2026-08-01 to 2026-08-27).
- **Ticket Value (s05)**: SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s05_tickets` ($26,196.34 across 2,244 tickets = $11.67 average ticket).

## Flash Summary Baseline (Stores 1–8)

| Store ID | Stored ZREL Sales | Stored Void Count | Counts in Flash Total |
| --- | --- | --- | --- |
| `1` | $1,501.42 | 0 | Yes |
| `2` | $1,950.34 | 0 | Yes |
| `3` | $1,272.29 | 0 | Yes |
| `4` | $1,083.50 | 0 | Yes |
| `5` (s05) | $1,071.85 | 0 | Yes |
| `6` | $1,037.41 | 0 | Yes |
| `7` | $1,282.91 | 0 | Yes |
| `8` | $1,077.03 | 0 | Yes |

## Reporting Caveats

- Flash figures reflect snapshot states; final Z-reports in `pos_s05_z_reports` cover 52 daily/shift reports up to 2026-08-26.
- Raw receipts table `receipts` contains 21,650 rows across the system, whereas `pos_s05_tickets` contains 2,244 store-specific records.
- Voids tracked in daily flash exclude offline refunds (`refunds` contains 48 records totaling $352.00 network-wide).
- Tenders for Store s05 sum to $27,828.36 across 2,171 records in `pos_s05_tenders`, exceeding net sales due to tax and tips.