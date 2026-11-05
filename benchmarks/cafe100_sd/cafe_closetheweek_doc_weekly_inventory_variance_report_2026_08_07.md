# Inventory Variance Report Reference (2026-08-01 to 2026-08-07)

Weekly close as of `2026-08-07 16:00:00` covering 40 `ingredients` across 4 `storage_locations`, 1,596 `receipts` ($19,975.39 gross), and -$13,526.66 in `total_variance_cost`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `par_levels` | Target inventory threshold per ingredient (40 rows). |
| `stock_counts` | Physical end-of-week count recorded on `2026-08-07` (40 rows). |
| `weekly_inventory_variance` | Weekly reconciliation table (40 rows) comparing physical counts to theoretical stock on `2026-08-07`. |
| `stock_movements` | Ledger of inventory inflows and outflows across the week (653 rows). |
| `waste_log` | Recorded spoilage or preparation waste (30 rows). |
| `goods_receipts` | Confirmed deliveries from 6 `suppliers` (14 headers, 63 `goods_receipt_lines`). |

## 2. Metrics & Formulas

- **Variance Quantity**: `variance_quantity = counted_quantity - expected_quantity` in `weekly_inventory_variance` (negative values indicate shrinkage or unrecorded depletion).
- **Total Variance Cost**: Sum of weekly inventory variance cost across all 40 `weekly_inventory_variance` rows, totaling `-13526.66` for the week ending `2026-08-07`.
- **Reported Receipt Count**: `receipt_count` in the weekly summary (`1523`) equals `receipt_payments` (1,522 rows, $21,306.14) plus `refunds` (1 row, $3.00), excluding 29 `receipt_voids` from the 1,596 total `receipts`.
- **Weekly Net Sales & Tax**: `net_sales` is `19636.4` and `tax_collected` is `1669.74` across the 1,523 settled receipts (`receipt_lines` total $13,807.00 across 3,240 rows; `receipt_line_modifiers` total $1,445.25 across 2,384 rows).
- **AP Settlement Match**: `ap_invoices_paid` (`14`) matches `ap_payments` (14 rows on `2026-08-07`, $7,552.78, avg $539.48) and `supplier_invoices` (14 rows, 63 `supplier_invoice_lines`).

## 3. Operational & Supply Chain Counts

| Table / Metric | Stored Rows / Value | Operational Window | Counts in Variance Close |
| --- | --- | --- | --- |
| `purchase_orders` | 6 rows ($2,995.71) | `2026-08-01` to `2026-08-04` | No (commitment only) |
| `goods_receipts` | 14 rows (63 lines) | `2026-08-01` to `2026-08-07` | Yes (increases expected stock) |
| `roast_batches` | 2 rows (4 inputs) | `2026-08-02` to `2026-08-05` | Yes (converts `green_coffee_lots`) |
| `water_filter_changes` | 2 rows (`filters_changed`) | `2026-08-07` to `2026-08-07` | No (operational KPI) |
| `survey_responses` | 6 rows (`survey_responses_received`) | `2026-08-07` to `2026-08-07` | No (operational KPI) |

## 4. Reporting Caveats

- `stock_counts` and `weekly_inventory_variance` are snapshot tables populated exclusively on `2026-08-07` (40 rows each, 1 row per ingredient, aggregated across the 4 `storage_locations`).
- `supplier_price_lists` holds 44 rows ($990.00 total, $22.50 average) for 40 `ingredients`; join via `view_supplier_price_change_and_pos_2026_08_04` (4 rows) when evaluating mid-week cost shifts.
- `green_coffee_lots` (4 rows) were received on `2026-07-25` prior to the `2026-08-01` week start, while `roast_batches` (2 rows) occurred `2026-08-02` to `2026-08-05`.
- Summary view `view_weekly_close_overview_2026_08_07` (1 row) and `weekly_store_sales_summary` (1 row, anchored to `2026-08-01`) store the locked weekly close figures.