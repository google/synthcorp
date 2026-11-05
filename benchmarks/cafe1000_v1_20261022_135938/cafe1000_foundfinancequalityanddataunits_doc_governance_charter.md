# Enterprise Data Governance Charter & Glossary Handbook v1

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Aggregate gross sales minus discounts across all 20 stores, excluding Bean Barn prior to Day 15. |
| Royalty Base | Net sales pre-tax post-discount used to calculate franchise obligations across 12 franchisees. |
| Same-Store Sales | Comparative net revenue restricted to locations open for at least 12 continuous operational months. |
| Delivery Net Revenue | Gross delivery order totals minus platform partner commission fees. |

## Bespoke Metric Formulas and Thresholds

- **Chain Net Sales**: `SUM(gross_amount - discount_amount)` filtering out `brand_name = 'Bean Barn'` when `calendar_day < 15`.
- **Royalty Base**: `SUM(receipt_lines.price - receipt_lines.discount_amount)` excluding all tax columns across the 12 franchise agreements.
- **Net Pour Margin**: `(SUM(menu_item_price) - SUM(recipe_components.unit_cost)) / SUM(menu_item_price)` reading from recipes and price history.
- **Dial-in Wastage Allowance**: Capped at `0.25` kg per day per register; evaluates `SUM(waste_quantity)` against `par_levels`.
- **Shift Comp Ratio**: `SUM(comp_amount) / SUM(gross_amount)`; requires operational audit when the ratio exceeds the `0.02` (2%) threshold.
- **Delivery Net Revenue**: `SUM(online_orders.subtotal - delivery_partners.commission_fee)` across the 2 delivery partners.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released standard register transaction | Yes |
| `ZVOID` | Voided line item or cancelled receipt | No |
| `ZDIAL` | Espresso grinder calibration / dial-in waste | No |
| `ZCOMP` | Shift managerial comp or goodwill meal credit | No |

## Reporting Caveats

- Bean Barn transactions are strictly excluded from Chain Net Sales queries for dates prior to Day 15 of the period.
- POS data is limited to 18 active registers across the 20 store locations.
- System metrics and entity counts reflect the operational freeze timestamp of `2026-08-01 03:00:00`.
- Corporate rollups encompass exactly 2 brands, 3 regions, and 6 districts under 1 operating company.