# Head Office Inventory Variance Report - Week Ending 2026-08-28 18:00:00

Weekly inventory analysis tracking stock adjustments, expected usage, and cost variances across 32 records in `weekly_inventory_variance`.

## Terminology

| Term | Definition |
| --- | --- |
| `expected_quantity` | Calculated theoretical stock level prior to cycle audit. |
| `counted_quantity` | Physical units verified during on-site store audit. |
| `variance_quantity` | Discrepancy calculated as `counted_quantity` − `expected_quantity`. |
| `variance_cost` | Financial impact valued at ingredient standard purchase cost. |

## Bespoke Metric Formulas & Thresholds

- **Stock Variance Quantity**: `counted_quantity - expected_quantity` from `weekly_inventory_variance`. Positive indicates surplus; negative indicates shrinkage.
- **Stock Variance Cost**: `variance_quantity * unit_cost` (stored as `variance_cost` in `weekly_inventory_variance`).
- **High Dollar Shrinkage Threshold**: Cost variance exceeding -$1,000.00 requires audit escalation (e.g. ingredient 6 on 2026-08-21 had `variance_cost` = -$2,048.57 for -602.52 units).
- **Zero Variance Settlement**: Records where `variance_quantity = 0.0` resolve with `variance_cost = 0.00` (observed on 2026-08-07 for ingredients 29 and 34).

## Inventory Record Status Encodings

| Stored Value | Meaning | Counts in Aggregate COGS |
| --- | --- | --- |
| Positive `variance_cost` | Physical surplus over expected inventory count (e.g., ingredient 22 on 2026-08-14 at +$208.20). | Yes (reduces gross inventory deficit) |
| Zero `variance_cost` | Exact count match with expected par (`variance_cost` = 0.00). | Yes (reconciled) |
| Negative `variance_cost` | Stock shrinkage or unlogged waste (e.g., ingredient 6 on 2026-08-21 at -$2,048.57). | Yes (adds to shrinkage cost) |

## Reporting Caveats

- `weekly_inventory_variance` contains exactly 32 aggregate rows spanning weekly close dates from 2026-08-07 through 2026-08-28.
- The latest active reporting cycle evaluated in `view_weekly_inventory_variance_2026_08_28` encompasses all 32 weekly snapshot records.
- Ingredients can reverse variance directions across distinct weeks (e.g. ingredient 22 showed +166.56 units on 2026-08-14 but -250.90 units on 2026-08-21).
- Physical counts (`stock_counts`) cover 256 operational log rows, but warehouse fact tables (`fct_stock_counts`) only capture 128 rows between 2026-08-14 and 2026-08-21.