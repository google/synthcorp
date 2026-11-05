# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue reported via POS Z-reports excluding tax and discounts; Store 1 reported 1523.91. |
| Void Count | Total voided transactions or lines from POS audit logs; reported as 0 for Store 1. |
| Flash Summary | Daily store-level sales roll-up covering 8 active stores in `view_daily_sales_flash_summary_*`. |
| Register Reconciliation | Balancing session tender totals against cash drawer counts in `register_reconciliations` (504 rows). |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `pos_z_reports` / daily flash views; Store 1 flash value is 1523.91.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` (414 rows) or `pos_voids_raw` (373 rows); evaluates to 0 in daily flash summary.
- **Register Reconciliation Variance** = SUM(`closing_amount` - `expected_amount`) across `register_reconciliations` records.

## Status and Store Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `store_id = 1` | Store s01; flash net sales 1523.91, void count 0 | Yes |
| `store_id = 2` | Store s02; flash net sales 1685.49, void count 0 | Yes |
| `store_id = 3` | Store s03; flash net sales 1216.78, void count 0 | Yes |
| `store_id = 4..8` | Stores s04–s08 (1050.70, 1210.57, 1202.31, 1137.72, 1150.93; void count 0) | Yes |

## Reporting Caveats

- Store s01 POS tables contain 3,475 tickets, 9,204 ticket items, and 81 Z-reports (2026-08-01 through 2026-08-27).
- Flash summary views cover exactly 8 store locations per partition (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_28`).
- Enterprise-wide void tables record 414 `receipt_voids` and 373 `pos_voids_raw`, but flash reporting reflects 0 voids for stores 1–8.
- Store operating timestamps across all store dimension records are standardized to `America/Los_Angeles`.