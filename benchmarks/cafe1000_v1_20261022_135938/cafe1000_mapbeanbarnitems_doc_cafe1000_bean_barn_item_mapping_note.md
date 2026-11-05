# Day 19 Bean Barn Item Mapping Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| `bb_item_to_product_xref` | Cross-reference table (40 rows) mapping legacy `bb_tbl_item` SKUs to enterprise `products` and `menu_items`. |
| `tmp_bb_price_normalise` | Day 19 pricing table (40 rows, gross $193.75, avg $4.84) deriving pre-tax base prices prior to the Day 20 cutover. |
| `conversion_factor` | Inventory recipe ratio converting Bean Barn legacy units into enterprise packaging units across 60 `bb_tbl_inventory_item` records. |

## 2. Metric Formulas

- **Normalised Base Price** = `ROUND(bb_tbl_item_price.price / 1.0725, 2)`: Backs out the 7.25% sales tax rate from legacy retail prices ($820.00 total across 40 items in `bb_tbl_item_price`, avg $20.50) into `tmp_bb_price_normalise` base prices.
- **Enterprise Extended Item Price** = `tmp_bb_price_normalise.normalised_price * (1 + 0.0725)`: Evaluates working retail amounts under the uniform 7.25% tax rate before Day 20 menu cutover.
- **Standard Inventory Equivalent** = `bb_tbl_inventory_item.pack_qty * conversion_factor`: Normalises legacy pack sizes for enterprise replenishment.

## 3. Merge Decision Encodings

| Stored value | Meaning | Included in Day 20 Cutover |
| --- | --- | --- |
| `map` | Legacy item directly mapped to existing enterprise product SKU. | Yes |
| `new` | Unique legacy item provisioned as a new enterprise product record. | Yes |
| `retire` | Discontinued Bean Barn SKU excluded from active enterprise catalog. | No |

## 4. Reporting Caveats

- `tmp_bb_price_normalise` holds 40 rows totalling $193.75 (mean $4.84); it reflects working pre-tax Day 19 state as of 2026-08-19 11:00:00 and expires at Day 20 cutover.
- Legacy retail ticket history in `bb_tbl_ticket` (13,195 rows, $114,767.50 gross) and `bb_tbl_ticket_line` (21,204 rows, $112,489.50) is tax-inclusive; do not retroactively strip tax using normalised price.
- Store mapping must use `bb_store_to_store_xref` (6 rows) when joining legacy `bb_tbl_store` units to enterprise `stores` (26 rows).
- Do not join `tmp_menu_reprice_20260810` (6 rows, $21.25 gross) to the 40-item mapping; it was an isolated intermediate reprice test.