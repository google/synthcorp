# Warehouse Model Guide: Intermediate Models (`int_`)

## Terminology

| Term | Definition |
| --- | --- |
| Channel Union | Union of POS tickets (`receipts`), delivery partners (`dd_orders`, `ue_orders`), and Shopify e-commerce (`shop_orders`). |
| Unified Customer | Resolved entity matching loyalty accounts (`loyalty_members`), online accounts (`web_customers`), and guest deliveries. |
| True Labor Cost | Actual hours from `time_punches` multiplied by hourly wage rates from `pplhr_compensations`. |
| Delivery Economics | Reconciled net revenue from third-party orders minus delivery adjustments and dispute penalties. |

## Bespoke Metrics

- **Channel Gross Sales** = SUM(`receipts.amount`) + SUM(`online_orders.gross_amount`) + SUM(`web_orders.total_amount`). Current baseline: $58,062.50 (POS), $14,508.75 (online), $14,922.00 (web).
- **Delivery Net Payout** = SUM(`dd_payouts.amount` + `ue_settlements.amount`) + SUM(`dd_adjustments.amount` + `ue_disputes.amount`). Columns read: `amount` from payout and adjustment tables. Threshold: flag variances where dispute deductions exceed -$50.00.
- **Labor Hours Variance** = SUM(`time_punches.duration`) - SUM(`sched_shifts.duration`). Threshold: flag store-days where overtime punches exceed scheduled shifts by > 1.5 hours.
- **Wholesale Realization Rate** = SUM(`wholesale_invoices.total_amount`) ÷ SUM(`wholesale_orders.total_amount`). Both baseline totals evaluate to $22,200.00 across 74 orders.

## Status Encodings

| Stored value | Meaning | Counts toward net volume |
| --- | --- | --- |
| `ZREL` | Released loyalty member status (`view_member_zrel_count_2026_08_08`). | Yes |
| `COMPLETED` | Fully tendered order across POS (`receipts`) or delivery. | Yes |
| `VOID` | Cancelled pre-tender transaction (`receipt_voids`: 122 rows). | No |
| `REFUND` | Reversal of settled sale (`refunds`: 16 rows, $72.00). | No (deduction) |

## Reporting Caveats

- `int_*` models currently hold 0 materialized rows; build queries against raw operational tables or historical fact snapshots (`fct_*_2026_05`, `_06`, `_07`).
- Online deliveries union 451 DashDrop orders ($3,883.00) and 418 UrbanEats orders ($3,518.00); filter by channel ID to prevent double-counting unified items.
- Tip pool records (`tip_pools`: 56 rows, $8,536.17) run 2026-08-01 to 2026-08-07 and exclude wholesale orders (74 rows, $22,200.00).
- Do not mix wholesale invoice lines (125 rows, $7,500.00) with wholesale order lines (113 rows, $6,780.00) when calculating open fulfillment.