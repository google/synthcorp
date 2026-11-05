# Store s02 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS register daily release figure summarizing net sales after item discounts and line comps. |
| Sales Flash | Daily provisional operational snapshot sourced from `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Void Count | Sum of aborted register tickets prior to tender commit, tracked via `pos_voids_raw` and `receipt_voids`. |
| Register Session | Terminal balancing period documented in `pos_s02_z_reports` and `register_reconciliations`. |

## Bespoke Metric Formulas

- **Flash Net Sales** = SUM(`pos_s02_z_reports.net_sales`) filtered to the reporting business date. Evaluated flash value for `store_id = 2` is $1,295.89.
- **Store Flash Void Count** = COUNT(`pos_voids_raw.void_id`) matching store and date; reads 0 for `store_id = 2` (network flash void total = 0 across stores 1–8).
- **Z-Report Reconciliation Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.total_amount`); reconciled against 36 `pos_s02_z_reports` rows.

## Status Encodings

| Stored value | Meaning | Counts toward flash revenue |
| --- | --- | --- |
| `ZREL` | POS Z-report released daily net sales. | Yes |
| `COMPLETED` | Finalized tender committed in `pos_s02_tickets`. | Yes |
| `VOID` | Voided transaction item/ticket (`pos_voids_raw`). | No |
| `REFUND` | Settled transaction reversed (`refunds`). | No |

## Reporting Caveats

- Store s02 reports $1,295.89 net sales and 0 voids in the daily flash; network peers range from $790.94 (`store_id = 4`) to $1,310.31 (`store_id = 1`), each with 0 voids.
- Single-day flash excludes post-close adjustments; cumulative Store 2 tables show 1,509 tickets ($15,125.79) and 36 Z-reports spanning 2026-08-01 through 2026-08-12.
- While system tables hold 169 total `pos_voids_raw` and 24 `refunds`, none fall within the active flash reporting partition for `store_id = 2`.
- Flash aggregates refresh daily; queries reading past 2026-08-12 must verify completed Z-reports before comparing flash to `fin_mart_daily_sales`.