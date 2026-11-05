# Warehouse Model Guide: Executive Reporting Marts (`rpt_`)

## Business Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Combined daily sales across 20 stores (8 company POS stores, 12 franchise locations). |
| Prime Labor | Direct store labor hours derived from `time_punches` (477 rows) and scheduled hourly wages. |
| COGS Depletion | Standard recipe component cost depleted per sold unit via `stock_movements` (1,537 rows). |
| Royalty Base | Net franchise sales reported via `franchise_daily_sales_reports` (84 records, $4,828.00 total). |

## Metric Formulas and Thresholds

- **Net Flash Sales** = SUM(`gross_amount`) − SUM(`discount_amount`) from `receipts` (6,123 records, $58,062.50 gross).
- **Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`receipt_id`) in `receipts`, baseline $9.48 across company POS.
- **Delivery Net Revenue** = SUM(`order_total`) from `dd_orders` (451 rows, $3,883.00) and `ue_orders` (418 rows, $3,518.00) minus delivery platform commission adjustments.
- **Loyalty Earn-to-Burn Ratio** = SUM(`points_spent`) ÷ SUM(`points_earned`) from `loyalty_point_ledger` across 800 accounts in 3 `loyalty_tiers`.

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `COMPLETED` | Fully tendered ticket; 6,123 records in `receipts`. | Yes |
| `VOID` | Cancelled pre-tender transaction; 122 records in `receipt_voids`. | No |
| `REFUND` | Reversal of processed sale; 16 transactions totaling $72.00. | No |
| `ZREL` | Active, fully released member account in `dim_customer`. | No |

## Reporting Caveats

- All persistent `rpt_` tables (`rpt_daily_sales_by_store`, `rpt_store_pnl_weekly`, `rpt_exec_scorecard_daily`) contain 0 rows; analysts must build queries against intermediate models or raw feeds.
- Franchise reporting spans 12 stores (`fr_f01` to `fr_f12`) covering 2026-08-01 through 2026-08-07; company POS contains data through 2026-08-08 13:00:00.
- Delivery settlements (`dd_payouts`: 8 records, $15,000.00; `ue_settlements`: 8 records, $11,500.00) post weekly on 2026-08-07, creating timing differences against daily order dates.
- Physical stock reconciliations in `stock_counts` (64 records) only exist for 2026-08-07; intermediate days rely entirely on perpetual movement estimates.