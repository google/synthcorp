# Allergen Matrix and Ingredient Guide

Simulation snapshot 2026-08-01 04:00:00: 16 `menu_items` across 4 `menu_lines` ($69.50 gross price sum, $4.34 average), 8 `modifier_options` across 3 `modifier_groups` ($4.95 gross sum, $0.62 average), and 40 `ingredients` mapped via 16 `recipes` and 25 `recipe_components`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Base Allergen | Allergen inherent to the 25 `recipe_components` linked to the 16 `recipes` (1:1 with `menu_items`). |
| Modifier Allergen | Allergen introduced by any of the 8 `modifier_options` (dairy milk, oat milk, almond milk, syrups, extra espresso shots). |
| Cross-Contact Surface | Shared preparation equipment among the 15 `equipment` rows (earliest record 2026-05-03) and 4 `storage_locations`. |
| Allergen Incident | Customer reaction logged in `incident_reports` (currently 0 rows) or flagged in `inspection_findings` (0 rows). |

## 2. Metrics & Thresholds

- **Recipe Component Density** = `COUNT(recipe_components.id) / COUNT(recipes.id)` = 25 / 16 = 1.5625 components per item.
- **Modifier Upcharge Average** = `SUM(modifier_options.price) / COUNT(modifier_options.id)` = $4.95 / 8 = $0.62 per option.
- **Ingredient Price Baseline** = `SUM(supplier_price_lists.price) / COUNT(supplier_price_lists.id)` = $820.00 / 40 = $20.50 across 6 `suppliers`.
- **Sanitation Compliance Rate** = `COUNT(sanitation_checks.id)` per shift template (6 `shift_templates`, 05:30 to 06:00 start); currently 0 checks logged.

## 3. Allergen & Option Encodings

| Stored / Tracked Group | Allergen Scope & Cross-Contact Rule | Counts as Major Allergen |
| --- | --- | --- |
| `dairy milk` | Milk allergen; requires dedicated pitcher and immediate steam wand purge. | Yes (Milk) |
| `almond milk` | Tree nut allergen; steamed on secondary wand to isolate from dairy/oat. | Yes (Tree Nuts) |
| `oat milk` | Gluten/wheat cross-contact risk; uses dedicated non-dairy pitcher. | Yes (Wheat/Gluten) |
| `syrups` / `extra espresso shots` | Filtered from the 4 `green_coffee_lots` (2026-07-25) and shelf-stable inputs; soy-free and egg-free unless dairy sauce is specified. | No |
| `bakery / food` | Subset of the 16 `menu_items` containing wheat/gluten, eggs, milk, or soy; handled with separate tongs across the 4 `storage_locations`. | Yes (Wheat, Eggs, Soy, Milk) |

## 4. Reporting Caveats

- Order-level allergen exposure cannot be queried from transactional sales yet: `receipts`, `receipt_lines`, `receipt_line_modifiers`, `online_orders`, and `catering_orders` all have 0 rows.
- While 14 `employees` (hired 2026-07-25 across 6 `job_roles`) and 4 `training_courses` exist, `training_completions` has 0 rows; allergen certification cannot be verified via completion joins.
- Active stock allergen audits must reference the 2 `purchase_orders` ($1,111.80 total) and 9 `purchase_order_lines` ($55.15 total) from 2026-08-01, because `goods_receipts`, `stock_counts`, and `waste_log` have 0 rows.
- Historical menu pricing (`menu_item_price_history`: 16 rows, $136.00 gross, $8.50 average) does not alter `recipes` or `recipe_components` mappings.