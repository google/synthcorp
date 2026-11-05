# Head Office Inventory Variance Report - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Expected Quantity | Modeled stock balance based on starting inventory, replenishment receipts, logged waste, and POS recipe depletions (`expected_quantity`). |
| Counted Quantity | Physical unit quantity recorded during store audit stock takes (`counted_quantity`). |
| Variance Quantity | Net difference between physical count and expected stock (`variance_quantity`). |
| Variance Cost | Dollar valuation of unit discrepancy based on standard supplier catalog pricing (`variance_cost`). |

## Metric Formulas and Thresholds

- **Stock Variance Quantity** = `counted_quantity` − `expected_quantity`; negative values represent unaccounted depletion/shrinkage, while positive values indicate count surpluses.
- **Stock Variance Cost** = `variance_quantity` × standard cost, stored directly in `variance_cost`. Ingredient 6 registered the report maximum shrinkage of -$2,048.57 (-602.52 units) on week ending 2026-08-21.
- **Zero Variance Threshold** = Discrepancy where `variance_quantity = 0.0` and `variance_cost = 0.0`, verified on 2026-08-07 for ingredient 29 (180.0 units) and ingredient 34 (50.0 units).

## Reporting Caveats

- Weekly snapshot views accumulate records across the 3-week operational window: `view_weekly_inventory_variance_2026_08_07` contains 8 rows, `view_weekly_inventory_variance_2026_08_14` contains 16 rows, and `view_weekly_inventory_variance_2026_08_21` contains 24 rows.
- Ingredient 22 inverted from an overage on 2026-08-14 (+166.56 units, +$208.20) to material shrinkage on 2026-08-21 (-250.90 units, -$313.62).
- Count reconciliations map directly to the 192 total store-level physical audits logged in `stock_counts` and 64 warehouse audits in `fct_stock_counts`.
- Variance calculations evaluate only ingredients with executed cycle counts across 2026-08-07, 2026-08-14, and 2026-08-21; ingredients without a count cycle do not generate zero-fill rows.