# Supplier Price-Change Notice and Replenishment Purchase Order Summary (2026-08-04 11:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Price Adjustment Rate | Uniform multiplier (`0.0732198687048061`) applied to baseline supplier prices effective `2026-08-04`. |
| Active Price Row | The `supplier_price_lists` record with the latest `effective_from` date for a given `supplier_id` and `ingredient_id`. |
| Replenishment PO | Open purchase order raised on `2026-08-04` across designated replenishment `supplier_type` categories. |

## 2. Highland Origin Coffee Merchants Price Schedule

Supplier `Highland Origin Coffee Merchants` (`supplier_id = 1`, `supplier_type = 'green coffee importer'`) applied a price adjustment rate of `0.0732198687048061` across 4 ingredients effective `2026-08-04`:

| `ingredient_id` | `ingredient_name` | `unit_of_measure` | `previous_unit_price` | `new_unit_price` | `effective_from` |
| --- | --- | --- | --- | --- | --- |
| 13 | Cups (12oz) | pack | $5.50 | $5.90 | 2026-08-04 |
| 14 | Espresso Machine Cleaner | bottle | $10.50 | $11.27 | 2026-08-04 |
| 18 | Cinnamon Roll | unit | $1.50 | $1.61 | 2026-08-04 |
| 26 | White Mocha Syrup | bottle | $10.50 | $11.27 | 2026-08-04 |

## 3. Metrics & Pricing Rules

- **New Unit Price** = `ROUND(previous_unit_price * (1 + 0.0732198687048061), 2)`, stored as a new row in `supplier_price_lists` (44 total rows, $990.00 cumulative unit price sum, $22.50 average).
- **Purchase Order Volume** = 6 total `purchase_orders` ($2,995.71 gross amount, $499.29 average) and 15 `purchase_order_lines` ($90.20 gross unit price sum, $6.01 average) recorded between `2026-08-01` and `2026-08-04`.

## 4. Replenishment Supplier Encodings

4 open purchase orders are active across the 4 replenishment supplier types (tracked in `view_supplier_price_change_and_pos_2026_08_04`, 4 rows):

| `supplier_type` | Meaning | Counts in Replenishment Summary |
| --- | --- | --- |
| `green coffee importer` | Primary coffee and cafe supplies importer (includes `supplier_id = 1`). | Yes (1 open PO) |
| `plant-milk distributor` | Alternative dairy replenishment supplier. | Yes (1 open PO) |
| `paper-goods wholesaler` | Disposables and packaging replenishment supplier. | Yes (1 open PO) |
| `cleaning-supplies vendor` | Sanitation and equipment chemical vendor. | Yes (1 open PO) |

## 5. Reporting Caveats

- `supplier_price_lists` retains one row per `effective_from` date (`40` baseline rows plus `4` rows effective `2026-08-04`); always filter for `MAX(effective_from)` per `ingredient_id` so the current price is the latest effective row.
- Only 4 of the 6 `purchase_orders` are open replenishment orders; the remaining 2 historical POs already have corresponding rows in `goods_receipts` (8 rows) and `supplier_invoices` (8 rows, $4,315.31 total).