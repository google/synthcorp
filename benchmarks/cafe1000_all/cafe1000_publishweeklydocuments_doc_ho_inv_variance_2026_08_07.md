# Head Office Inventory Variance Report - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Expected Quantity | Theoretical stock level calculated prior to physical count (`expected_quantity`). |
| Counted Quantity | Physical stock verified during cycle counts on `week_end_date` (`counted_quantity`). |
| Variance Quantity | Quantitative stock deviation: `counted_quantity` minus `expected_quantity` (`variance_quantity`). |
| Variance Cost | Extended monetary valuation of the variance based on unit cost (`variance_cost`). |

## Bespoke Metrics & Thresholds

- **Variance Quantity** = `counted_quantity` - `expected_quantity` (Ingredient 23 has +154.96, Ingredient 6 has -66.41).
- **Variance Cost** = extended valuation in `variance_cost`; net portfolio variance cost is -$81.13 across 8 reported items.
- **Shrinkage Alert Threshold** = `variance_cost` < 0.00; flags shortages such as Ingredient 6 (-$225.79), Ingredient 19 (-$16.40), Ingredient 20 (-$15.00), and Ingredient 17 (-$7.28).
- **Overage Alert Threshold** = `variance_cost` > 0.00; flags surplus stock including Ingredient 23 (+$170.46) and Ingredient 11 (+$12.48).

## Discrepancy Classification Encodings

| Stored Value / Direction | Meaning | Counts Toward Shrinkage |
| --- | --- | --- |
| `SHORTAGE` (`variance_quantity < 0`) | Unaccounted loss or under-portioning (4 records: IDs 6, 17, 19, 20). | Yes |
| `OVERAGE` (`variance_quantity > 0`) | Unrecorded receipt or over-portioning (2 records: IDs 11, 23). | No |
| `BALANCED` (`variance_quantity = 0`) | Perfect physical count match (2 records: IDs 29, 34). | No |

## Reporting Caveats

- Only 8 of 40 catalog items in `ingredients` are populated in `weekly_inventory_variance` for week ending 2026-08-07.
- Simulation operational timestamp is 2026-08-07 17:00:00, capturing cycle counts conducted prior to the 18:00:00 weekly close.
- All 64 rows in `stock_counts` are dated 2026-08-07; historical intraday movements (1,348 rows in `stock_movements`) are already reconciled into `expected_quantity`.
- Waste deductions from `waste_log` (30 rows) are cleared into theoretical book stock before computing final weekly variance.