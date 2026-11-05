# CEO Store Network Performance Ranking (sbx_ceo)

Operational synthesis across 26 stores (8 corporate `pos_s01`–`pos_s08`, 12 franchise `fr_f01`–`fr_f12`, and 6 partner sites) covering 2026-07-18 through 2026-08-25.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Network Scorecard | Multi-factor ranking synthesizing corporate POS and franchise daily sales submissions. |
| Guest Throughput | Total completed guest transactions per scheduled labor hour or operating window. |
| Revenue Productivity | Net sales generated per store against labor hours and property allocations. |
| Flash Register Sales | Terminal-settled gross receipts before reconciliation against `pos_z_reports`. |

## 2. Metrics

- **Store Net Sales** = SUM(`receipt_lines.amount`) − SUM(`refunds.amount`) − SUM(`pos_discounts_raw.amount`). Evaluated daily across 32,629 receipts ($338,740.99 total gross volume).
- **Guest Throughput Index** = COUNT(`receipts.receipt_id`) ÷ NULLIF(SUM(`int_labor_hours.hours`), 0). Corporate target is ≥ 18.0 tickets per labor hour.
- **Tender Variance Ratio** = ABS(SUM(`cardproc_transactions.amount`) − SUM(`pos_tenders.amount`)) ÷ SUM(`pos_tenders.amount`). Variance > 0.015 flags an operational audit.
- **Composite Store Rank Score** = 0.50 × Normalized Sales + 0.30 × Throughput Index + 0.20 × (1 − `rpt_void_rate_daily.void_rate`). Top decile qualifies for network award tier.

## 3. Status Encodings

| Stored value | Meaning | Counts toward ranking |
| --- | --- | --- |
| `ACTIVE_L2` | Certified active trading location across 26 lease properties. | Yes |
| `ZREL` | Zero-revenue promotional or points reward fulfillment (`reward_redemptions`). | No |
| `COMPLETED` | Fully tendered ticket in `receipts` or `bb_tbl_ticket`. | Yes |
| `VOID` | Cancelled pre-handover ticket (372 rows in `receipt_voids`). | No |

## 4. Reporting Caveats

- Corporate retail lines (`pos_s01`–`pos_s08`) record granular ticket items, while 12 franchisees aggregate daily metrics via `franchise_daily_sales_reports` (288 rows, $16,708.00 gross).
- Sandbox model `sbx_ceo_store_ranking` contains 0 rows; analysts must pull rank inputs directly from `ops_mart_store_scorecard` (350 rows) and `fct_receipts` (34,640 rows).
- Full receipts span 2026-07-18 to 2026-08-25, but daily labor and drawer summaries start 2026-08-01; CEO comparisons prior to 2026-08-01 lack labor normalization.
- Exclude third-party delivery orders (1,400 `dd_orders`, 1,362 `ue_orders`) when evaluating in-store register footfall and throughput.