# Brand Standards Guide Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Primary Palette | Approved color specifications governing physical fit-outs across 20 stores and 26 properties. |
| Menu Typography | Approved font and layout hierarchy applied across all 4 `menu_lines` and 16 active `menu_items`. |
| Packaging Iconography | Visual marks and regulatory icons applied to packaged goods across 40 `products` and 6 `roast_profiles`. |
| Barista Apparel | Standardized apron and dress code mandated for 112 `employees` across 6 operational `job_roles`. |

## 2. Metric Formulas & Thresholds

- **Menu Price Conformance** = SUM(`menu_items.price`) ÷ COUNT(`menu_items.id`). Target average benchmark is exactly $4.34 across all 16 items ($69.50 total).
- **Product Packaging Compliance** = SUM(`products.price`) ÷ COUNT(`products.id`). Target average benchmark is $12.06 across 40 catalog SKUs ($482.25 total).
- **Roast Profile Window** = Weight loss factor reading from `roast_profiles.loss_factor`; must fall strictly within the range of 0.14 to 0.22.
- **Price List Alignment** = SUM(`price_list_items.price`) ÷ COUNT(`price_list_items.id`). Expected standard across 120 lines is $60.50 ($7,260.00 total).

## 3. Brand & Format Encodings

| Stored value | Meaning | Counts toward brand audit |
| --- | --- | --- |
| `BRAND_1` | Core company retail concept (1 of 2 registered `brands`). | Yes |
| `BRAND_2` | Secondary express/licensed concept (2 of 2 registered `brands`). | Yes |
| `PZ_01` | Flagship urban signage and display standard (1 of 3 `price_zones`). | Yes |
| `PZ_02` | Standard suburban inline store format (2 of 3 `price_zones`). | Yes |
| `PZ_03` | Drive-thru / compact store format (3 of 3 `price_zones`). | Yes |

## 4. Reporting Caveats

- Packaging iconography validation covers 16 `product_specifications` tied directly to active menu recipes.
- Modifier typography formatting is constrained to 3 `modifier_groups` containing 8 `modifier_options` ($0.79 average surcharge).
- Store branding leases cover 26 `leases` executed between 2025-01-01 and 2026-01-01 across 4 `landlords`.
- Audit baseline reflects system state as of 2026-08-01 05:00:00 across 58 executed system transactions.