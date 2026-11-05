# Café 1000 — Pricing and Markdown Policy Reference

Operational state as of 2026-08-01 05:00:00: 20 stores across 3 regions and 6 districts in America/Los_Angeles timezone, managing 40 products and 16 menu items.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Price Zone | Regional pricing partition mapped across 3 active `price_zones` and 3 `price_lists`. |
| Catalog Item Price | Product-level wholesale and packaged retail price defined in `price_list_items`. |
| Menu Base Price | Prepared beverage and food point-of-sale retail price stored in `menu_items`. |
| Pastry Discard | Daily unsold bakery stock cleared at store close and recorded to `waste_log`. |

## 2. Metrics and Formulas

- **Average Price List Item** = SUM(`price_list_items.price`) ÷ COUNT(`price_list_items.id`); benchmark is $60.50 ($7,260.00 total across 120 rows).
- **Average Menu Item Price** = SUM(`menu_items.base_price`) ÷ COUNT(`menu_items.id`); baseline is $4.34 ($69.50 total across 16 rows).
- **Historical Menu Price Shift** = SUM(`menu_item_price_history.price`) ÷ COUNT(`menu_item_price_history.id`); stands at $8.50 ($136.00 across 16 rows).
- **Pastry Discard Rate** = SUM(`waste_log.quantity`) ÷ SUM(`stock_movements.quantity`); daily threshold capped at 5% per store before management review.

## 3. Status and Tier Encodings

| Stored value | Meaning | Counts toward retail sales |
| --- | --- | --- |
| `ACTIVE` | Operational pricing or running promotion (1 active in `promotions`). | Yes |
| `PENDING` | Unapproved markdown or pending entry in `price_change_requests`. | No |
| `DISCARD` | Pastry end-of-day waste write-off; logged at zero realized revenue. | No |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, tables `markdowns` and `waste_log` contain 0 rows; historical markdowns and discards are currently unpopulated.
- The 40 items in `products` are mapped across 120 `price_list_items` (exactly 3 pricing tiers per product).
- Retail `price_zones` (3 rows) operate independently from the 3 `wholesale_price_tiers` used by the 40 wholesale accounts.
- Only 1 campaign is registered in `promotions`; store-level override markdowns require prior corporate authorization.