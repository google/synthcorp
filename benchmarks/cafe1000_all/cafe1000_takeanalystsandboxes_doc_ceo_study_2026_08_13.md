# CEO Store Network Performance Ranking (sbx_ceo)

## Terminology

| Term | Definition |
| --- | --- |
| Store Network | 20 total `stores` distributed across 6 `districts`, 3 `regions`, and 12 `franchisees`. |
| Guest Throughput | Transaction order volume evaluated from 9,885 `receipts` across active register sessions. |
| Revenue Productivity | Gross sales volume synthesized from 23,531 `receipt_lines` totaling $104,949.25. |
| Scorecard Unit | Store operational record populated in `ops_mart_store_scorecard` (8 corporate pilot stores). |

## Metric Formulas and Thresholds

- **Net Guest Throughput** = COUNT(`receipts.receipt_id`) − COUNT(`receipt_voids.void_id`). Benchmark is 9,885 gross receipts minus 195 voids (9,690 net guest tickets, averaging $10.30 per ticket).
- **Settled Revenue Productivity** = SUM(`receipt_payments.amount`). Full network ledger reflects $108,198.01 across 9,521 settled tender rows.
- **Modifier Attach Productivity** = SUM(`receipt_line_modifiers.amount`) ÷ COUNT(`receipt_lines.line_id`). Network baseline is $0.74 per modifier line across 17,558 modifier records ($13,038.25 total).
- **Franchise Sales Compliance** = SUM(`franchise_daily_sales_reports.amount`) ÷ 144 reporting days. Baseline benchmark is $57.92 per store-day ($8,340.00 total across 12 franchisees, 2026-08-01 to 2026-08-12).

## Status Encodings

| Stored value | Meaning | Counts in Ranking |
| --- | --- | --- |
| `receipt_payments` | Valid settled tenders ($108,198.01 across 9,521 rows). | Yes |
| `refunds` | Processed transaction refunds ($104.00 across 24 records). | Deducted |
| `receipt_voids` | Register voids prior to settlement (195 rows). | No |
| `America/Los_Angeles` | Store operational timezone across all 20 `stores`. | Yes |

## Reporting Caveats

- `sbx_ceo_store_ranking` currently contains 0 staged rows; analysts must synthesize rankings from `ops_mart_store_scorecard` (8 rows as of 2026-08-12) and `fct_receipts` (3,838 rows).
- Direct register POS ticket tables cover corporate stores `pos_s01` through `pos_s08` (ranging from 974 tickets in s03 to 1,562 tickets in s01); the 12 franchise locations must be queried via `franchise_daily_sales_reports`.
- Refunds (24 rows, $104.00) and delivery platform disputes (`dd_adjustments` at -$63.00, `ue_disputes` at -$61.40) post into external tables, not negative `receipt_lines`.
- Simulation window cuts off at 2026-08-13 14:00:00; August 13 contains partial intraday data.