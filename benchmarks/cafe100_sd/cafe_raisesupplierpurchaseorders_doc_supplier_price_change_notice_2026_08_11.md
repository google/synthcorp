# Supplier Price-Change Notice and Replenishment PO Summary (2026-08-11 11:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Effective Price Row | One row in `supplier_price_lists` (48 total rows, $1,176.00 sum, $24.50 avg) keyed by `(supplier_id, ingredient_id, effective_from)`. |
| Current Unit Price | The `unit_price` on the row with the maximum `effective_from` date for a given `supplier_id` and `ingredient_id`. |
| Replenishment PO | An open order in `purchase_orders` (10 total rows, $4,711.35 gross, 2026-08-01 to 2026-08-11) and `purchase_order_lines` (19 rows, $106.81 sum). |

## 2. Price Adjustment Formula & Schedule

- **Price Adjustment Rate** = `0.03013027481781252` applied to `previous_unit_price` as `ROUND(previous_unit_price * (1 + 0.03013027481781252), 2)` for `supplier_id = 1` (`Highland Origin Coffee Merchants`, `supplier_type = 'green coffee importer'`) on `effective_from = '2026-08-11'`.

| `ingredient_id` | `ingredient_name` | `unit_of_measure` | `previous_unit_price` | `new_unit_price` | `effective_from` |
| --- | --- | --- | --- | --- | --- |
| 13 | Cups (12oz) | pack | $5.90 | $6.08 | 2026-08-11 |
| 14 | Espresso Machine Cleaner | bottle | $11.27 | $11.61 | 2026-08-11 |
| 18 | Cinnamon Roll | unit | $1.61 | $1.66 | 2026-08-11 |
| 26 | White Mocha Syrup | bottle | $11.27 | $11.61 | 2026-08-11 |

## 3. Replenishment Supplier Encodings

4 open purchase orders are raised across 4 of the 6 rows in `suppliers`:

| Stored `supplier_type` | Meaning | Counts in 2026-08-11 Replenishment Run |
| --- | --- | --- |
| `green coffee importer` | Primary coffee and cafe supply importer (includes `Highland Origin Coffee Merchants`, `supplier_id = 1`). | Yes (1 open PO) |
| `plant-milk distributor` | Alternative dairy supplier. | Yes (1 open PO) |
| `paper-goods wholesaler` | Disposables and packaging supplier. | Yes (1 open PO) |
| `cleaning-supplies vendor` | Sanitation and equipment chemical vendor. | Yes (1 open PO) |

## 4. Reporting Caveats

- `supplier_price_lists` keeps one row per `effective_from` date and never overwrites historical prices; queries must filter for the latest `effective_from` row per ingredient to avoid duplicating the 40 `ingredients` across the 48 price list rows.
- `view_supplier_price_change_and_pos_2026_08_11` (4 rows) and `view_supplier_price_change_and_pos_2026_08_04` (4 rows, $30.05 total, $7.51 average) track the 4 affected items and 4 open replenishment POs per cycle.
- Settled orders reside in `goods_receipts` (22 rows, 99 lines) and `supplier_invoices` (22 rows, $12,022.13 gross).