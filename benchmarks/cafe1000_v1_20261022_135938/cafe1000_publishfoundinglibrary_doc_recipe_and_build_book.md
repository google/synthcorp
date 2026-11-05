# Recipe and Build Book Reference Note

Standard beverage builds, extraction specs, and ingredient components as of 2026-08-01 04:00:00 across 20 stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Recipe | Master build formula recorded in `recipes` (16 active rows), mapped 1:1 to catalog `menu_items`. |
| Recipe Component | Single ingredient line item within `recipe_components` (43 rows) linked to `ingredients` (40 rows). |
| Modifier Option | Add-on or recipe customization in `modifier_options` (8 options across 3 `modifier_groups`). |
| Product Specification | Controlled beverage extraction and build profile stored in `product_specifications` (16 rows). |

## 2. Extraction and Build Specs

- **Component Density Ratio** = COUNT(`recipe_components.id`) ÷ COUNT(`recipes.id`), targeting 2.69 ingredient components per finished build (43 components across 16 recipes).
- **Roast Loss Factor** = Roast profile dev metric in `roast_profiles` (6 active profiles), bounded between 0.14 and 0.22.
- **Active Menu Item Base Price** = SUM(`menu_items.base_price`) ÷ COUNT(`menu_items.item_id`), maintaining an operational average of $4.34 ($69.50 total across 16 items).
- **Modifier Add-On Threshold** = SUM(`modifier_options.price_delta`) ÷ COUNT(`modifier_options.option_id`), fixing the average add-on delta at $0.79 ($6.30 total across 8 options).

## 3. Category Encodings

| Stored value | Meaning | Counts toward beverage builds |
| --- | --- | --- |
| `menu_lines` | Beverage and food classification headers (4 stored lines). | Yes |
| `modifier_groups` | Customization clusters: dairy, syrups, shot modifiers (3 stored groups). | Yes |
| `roast_profiles` | Batch bean profiles governing extraction kinetics (6 stored profiles). | Yes |
| `green_coffee_lots` | Certified green bean input lots (4 lots dated 2026-07-25 to 2026-07-28). | Yes |

## 4. Reporting Caveats

- All 16 builds in `recipes` map directly to 16 `menu_items` and 16 `product_specifications`; unmapped recipes do not exist.
- Menu pricing reports must differentiate current catalog prices ($4.34 average in `menu_items`) from historical pricing ($8.50 average across 16 records in `menu_item_price_history`).
- Beverage execution queries must pull modifiers from `modifier_options`; `receipt_line_modifiers` currently contains 0 rows.
- Calibrations govern 120 active espresso machine and grinder assets recorded in `equipment` as of 2026-07-15.