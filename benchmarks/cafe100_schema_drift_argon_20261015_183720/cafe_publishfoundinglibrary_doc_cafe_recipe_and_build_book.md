# Recipe and Drink Build Book (`doc_cafe_recipe_and_build_book.md`)

As of 2026-08-01 04:00:00: 16 `menu_items` ($69.50 sum, $4.34 average) across 4 `menu_lines`, mapped to 16 `recipes` and 25 `recipe_components` drawing from 40 `ingredients`. Customization uses 3 `modifier_groups` and 8 `modifier_options` ($4.95 sum, $0.62 average).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Canonical Recipe | 1:1 mapping linking each of the 16 `menu_items` to its formulation in `recipes`. |
| Bill of Materials (BOM) | The 25 `recipe_components` rows defining exact `ingredient_id` and `quantity_per_unit` per recipe. |
| Morning Dial-In | Pre-service espresso calibration logged in `grinder_calibrations` (`grind_setting`, `dose_g`, `yield_g`, `shot_time_s`) and `ZDIAL` receipts. |
| `milk_frothing_allowance` | Fixed $0.35 cost addition applied to theoretical costs for `Latte & Specialty Drinks` to cover steaming purge and pitcher waste. |

## 2. Metrics & Formulas

- **Base Theoretical Cost** = `SUM(recipe_components.quantity_per_unit * supplier_price_lists.unit_cost)` joined on `ingredient_id` (40 rows in `supplier_price_lists`, $820.00 total, $20.50 average).
- **Adjusted Drink Cost** = Base Theoretical Cost + `$0.35` (`milk_frothing_allowance`) WHERE `menu_lines` category is `Latte & Specialty Drinks`; otherwise equals Base Theoretical Cost.
- **Dial-In Extraction Ratio** = `yield_g / dose_g` from `grinder_calibrations` evaluated alongside `shot_time_s` and `grind_setting` (0 rows currently logged).
- **Customized Ticket Item Price** = `menu_items` base price + `SUM(modifier_options)` price via `receipt_line_modifiers`.

## 3. Encodings & Categories

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZDIAL` | Morning espresso dial-in test receipt logged in `receipts` (0 rows). | No (Counted as calibration usage) |
| `Latte & Specialty Drinks` | `menu_lines` category triggering the $0.35 `milk_frothing_allowance`. | Yes (when sold on standard receipts) |

## 4. Reporting Caveats

- At simulation timestamp `2026-08-01 04:00:00`, `receipts`, `receipt_lines`, `receipt_line_modifiers`, `grinder_calibrations`, `stock_movements`, and `waste_log` all contain 0 rows; cost analysis must rely on static `recipes` and `supplier_price_lists`.
- Do not double-count `ZDIAL` receipts alongside `grinder_calibrations` when calculating pre-open coffee bean depletion.
- `menu_item_price_history` holds 16 rows ($136.00 sum, $8.50 average), whereas active `menu_items` sum to $69.50 ($4.34 average); always filter for current active pricing in margin queries.
- Customizations from the 8 `modifier_options` alter actual ingredient depletion vs. static `recipe_components` only when `receipt_line_modifiers` rows exist.