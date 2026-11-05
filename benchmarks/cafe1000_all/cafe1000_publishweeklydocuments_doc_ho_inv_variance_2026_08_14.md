# Head Office Inventory Variance Report - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Expected Quantity | Theoretical stock level calculated prior to physical count (`expected_quantity`). |
| Counted Quantity | Physical inventory units verified during the store audit (`counted_quantity`). |
| Variance Quantity | Delta between physical count and theoretical balance (`variance_quantity`). |
| Variance Cost | Total monetary value of the variance evaluated at ingredient cost (`variance_cost`). |

## 2. Metric Formulas and Thresholds

- **Variance Quantity** = `counted_quantity` − `expected_quantity` (positive indicates overage; negative indicates loss/shrinkage).
- **Variance Cost** = `variance_cost` as stored, representing `variance_quantity` multiplied by unit cost.
- **Reporting Period Batch** = Exactly 8 distinct `ingredient_id` records evaluated per cycle in `weekly_inventory_variance` (16 total rows across 2026-08-07 and 2026-08-14).

## 3. Reporting Caveats

- `weekly_inventory_variance` tracks 8 ingredients per reporting week, out of 40 active items in `ingredients`.
- For week ending 2026-08-14, maximum dollar shrinkage is ingredient 4 (-5.5 units, -$66.00) and maximum surplus is ingredient 22 (+166.56 units, +$208.20).
- Zero-variance entries (ingredients 29 and 34 on 2026-08-07) are explicitly stored with `variance_quantity = 0.0` and `variance_cost = 0.0`.
- Snapshot view `view_weekly_inventory_variance_2026_08_14` contains 16 cumulative records across both week endings, whereas `view_weekly_inventory_variance_2026_08_07` contains 8 records.