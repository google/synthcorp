# Allergen Matrix and Cross-Contamination Reference

Operational reference for allergen tracking across 4 menu lines, 16 menu items, 16 recipes, and 43 recipe components as of 2026-08-01 04:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Allergen Declaration | Explicit profile of regulated food allergens flagged on a base item or component. |
| Modifier Allergen | Allergen introduced dynamically via customer selection in `modifier_options`. |
| Cross-Contact Risk | Operational exposure where allergen proteins transfer via shared steam wands, pitchers, or bakery tongs. |
| Specification Profile | Master formulation specs registered in `product_specifications` (16 records). |

## 2. Metric Formulas and Thresholds

- **Item Specification Coverage** = COUNT(DISTINCT `product_specifications.product_id`) ÷ COUNT(`menu_items.id`). Threshold: 1.00 (16 specs across 16 menu items; must never fall below 100%).
- **Component Complexity Rate** = COUNT(`recipe_components.id`) ÷ COUNT(`recipes.id`). Baseline: 43 ÷ 16 = 2.69 components per recipe.
- **Modifier Surcharge Average** = SUM(`modifier_options.price_adjustment`) ÷ COUNT(`modifier_options.id`). Baseline: $6.30 ÷ 8 = $0.79 average surcharge across alternative dairy and syrup options.

## 3. Allergen Class Encodings

| Stored Code | Target Ingredients & Cross-Contact Matrix | Requires Dedicated Tool |
| --- | --- | --- |
| `DAIRY` | Cow milk, whole milk, cream, butter in bakery items. | Yes (separate steam pitcher) |
| `SOY` | Soy milk beverage alternatives, soy lecithin. | Yes (dedicated pitcher/rinse) |
| `OAT` | Oat milk bases; oat grains prone to cereal cross-contact. | Yes (dedicated pitcher) |
| `ALMOND` | Almond milk modifiers, nut flour, tree nut inclusions. | Yes (color-coded pitcher) |
| `GLUTEN` | Wheat flour bakery items and cereal thickeners. | Yes (dedicated bakery tongs) |

## 4. Reporting Caveats

- The table `allergen_declarations` contains 0 rows; analytical reports must join `recipe_components` (43 rows) to `ingredients` (40 rows) and `product_specifications` (16 rows) rather than querying declarations directly.
- Substitutions across 3 `modifier_groups` and 8 `modifier_options` alter the served allergen profile without modifying base `recipes` records.
- 8 `supplier_certifications` are on file (all valid through 2027-08-01) validating raw agricultural supplier claims across 6 suppliers.
- Cross-contamination rinses and physical tool segregation are manual procedures not logged in POS line items.