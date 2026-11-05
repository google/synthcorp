# Weekly Inventory Variance Report — Week Ending 2026-08-14

## 1. Terminology

| Term | Definition |
| --- | --- |
| Stock Count | Physical inventory record in `stock_counts` (80 total rows across 2026-08-07 and 2026-08-14; 40 rows per weekly close across 4 `storage_locations`). |
| Par Level | Target inventory baseline stored in `par_levels` (40 rows, one per item in `ingredients`). |
| Weekly Variance | Row in `weekly_inventory_variance` (80 total rows for 2026-08-07 and 2026-08-14) comparing physical counts against theoretical stock. |
| Waste Log | Explicit spoilage recorded in `waste_log` (61 rows) and reflected in `stock_movements` (1,307 rows). |
| Close Overview | Summary view (`view_weekly_close_overview_2026_08_07` and `view_weekly_close_overview_2026_08_14`, 1 row each) aggregating weekly KPIs. |

## 2. Metrics & Formulas

- **`variance_quantity`** = `counted_quantity` − `expected_quantity` in `weekly_inventory_variance`. Negative values indicate shrinkage or unrecorded waste.
- **`total_variance_cost`** = $-22,220.24 for `week_start_date` `'2026-08-08'` to `week_end_date` `'2026-08-14'` (compared to $-13,526.66 in `view_weekly_close_overview_2026_08_07`).
- **Weekly `net_sales`** = $19,296.22 with `tax_collected` = $1,640.58 across `receipt_count` = 1,483 for 2026-08-08..2026-08-14 (out of 3,165 cumulative `receipts` totaling $39,625.19 gross from 2026-08-01..2026-08-14).
- **Weekly `ap_invoices_paid`** = 14 rows in `ap_payments` for the week (28 cumulative `ap_payments` from 2026-08-07..2026-08-14 totaling $15,306.29, matching 28 `supplier_invoices` and 28 `goods_receipts` across 126 line items).
- **Weekly Operational Counters** = `filters_changed` is 2 (out of 4 total rows in `water_filter_changes` from 2026-08-07..2026-08-14); `survey_responses_received` is 6 (out of 12 total rows in `survey_responses` across 2 `customer_surveys`).

## 3. Purchasing & Price Views

| Stored Object | Meaning | Row Count / Amount |
| --- | --- | --- |
| `supplier_price_lists` | Active vendor catalog across 6 `suppliers` and 40 `ingredients`. | 48 rows ($1,176.00 total, $24.50 avg) |
| `purchase_orders` | Issued orders (2026-08-01..2026-08-11) with 19 `purchase_order_lines`. | 10 rows ($4,711.35 total, $471.14 avg) |
| `view_supplier_price_change_and_pos_2026_08_04` | Week 1 supplier price variance and PO audit view. | 4 rows ($30.05 total, $7.51 avg) |
| `view_supplier_price_change_and_pos_2026_08_11` | Week 2 supplier price variance and PO audit view. | 4 rows |

## 4. Reporting Caveats

- `stock_counts` and `weekly_inventory_variance` only exist for close dates `2026-08-07` and `2026-08-14` (40 rows per date); filter by date to avoid doubling counts across the 80-row tables.
- Theoretical depletion uses `recipes` (16 rows) and `recipe_components` (25 rows) applied to `receipt_lines` (6,198 rows, $27,096.50) and `receipt_line_modifiers` (6,476 rows, $3,344.50), excluding 60 `receipt_voids`.
- Coffee roasting transforms 4 `green_coffee_lots` (dated `2026-07-25`) via 4 `roast_batches` and 6 `roast_batch_inputs` (`2026-08-02`..`2026-08-12`).
- `weekly_store_sales_summary` (2 rows) lists `2026-08-01` and `2026-08-08` (week start dates), whereas `weekly_inventory_variance` keys on week end dates (`2026-08-07` and `2026-08-14`).