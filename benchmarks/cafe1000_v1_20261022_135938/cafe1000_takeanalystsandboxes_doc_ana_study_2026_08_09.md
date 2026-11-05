# Ana Menu Price Elasticity and Promotional Lift Reference

Operational benchmark for the `sbx_ana` analytics workspace across 20 store locations for the evaluation window 2026-08-01 through 2026-08-09 (simulation timestamp 2026-08-09 14:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `sbx_ana` family | Sandbox models (`sbx_ana_menu_elasticity`, `sbx_ana_menu_elasticity_prices`, `sbx_ana_promo_lift_test`, `sbx_ana_promo_lift_control`), currently holding 0 staging rows. |
| Test store | Assigned store operating altered price list items (`price_list_items`, 120 rows across 3 `price_zones`). |
| Control store | Baseline counterpart selected from active store fleet (`stores`, 20 rows, America/Los_Angeles). |
| Promo redemption | Claim record in `promotion_redemptions` (1,978 rows) linked to the 2 active entries in `promotions`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Promotional Lift** = `(SUM(test.net_amount) - SUM(ctrl.net_amount)) / SUM(ctrl.net_amount)` reading `receipt_lines.net_amount` across 15,682 receipt lines ($68,590.50 gross).
- **Price Elasticity of Demand (PED)** = `(% Δ quantity) / (% Δ unit_price)` reading `receipt_lines.quantity` and price changes tracked between `menu_items.base_price` (16 rows, $69.50 cumulative) and `menu_item_price_history` (16 rows, $136.00 cumulative).
- **Net Margin Impact** = `SUM(receipt_lines.line_total + receipt_line_modifiers.modifier_price - recipe_cost)` reading `receipt_lines.line_total` and `receipt_line_modifiers.modifier_price` (11,663 rows, $8,947.75 gross).
- **Elasticity Threshold** = Menu items with `|PED| > 1.20` are classified elastic; margin impacts must evaluate both item base price and the 11 modifier options in `modifier_options`.

## 3. Cohort and Status Encodings

| Stored value | Meaning | Counts toward study |
| --- | --- | --- |
| `TEST` | Store assigned to test price lists in `price_lists` (3 total lists). | Yes |
| `CONTROL` | Unadjusted baseline location among the 20 corporate stores. | Yes |
| `FRANCHISE` | Handled via `franchise_daily_sales_reports` (96 rows, $5,536.00 gross). | No |

## 4. Reporting Caveats

- All four `sbx_ana_*` sandbox tables contain 0 rows; analysts must pull production transactions from `receipts` (6,854 rows, $66,583.33) and `receipt_lines` (15,682 rows).
- POS test feeds (`pos_s01` through `pos_s08`) span 2026-08-01 through 2026-08-08; 2026-08-09 transactions are live receipts only.
- Add-on modifiers must be joined through `receipt_line_modifiers` ($0.77 average ticket) rather than inferred from beverage base prices.
- Promotional lift calculations must isolate the 1,978 redemptions from the 16 logged refunds ($72.00 total across 16 rows).