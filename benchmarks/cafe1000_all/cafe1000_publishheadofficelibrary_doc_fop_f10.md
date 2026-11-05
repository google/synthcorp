# Franchise Onboarding Pack: Store F10

Reference charter for franchisee store f10 across territory onboarding, wholesale supply replenishment, and POS configuration as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchise Territory | Assigned operating region mapped in `franchise_territories` (12 total network territories). |
| Supply Replenishment Account | Commercial purchasing profile in `wholesale_accounts` (40 accounts across network) linked to 1 of 3 `wholesale_price_tiers`. |
| POS Terminal Config | Station hardware profile in `pos_terminal_configs` (18 rows) mapping register hardware to `pos_software_versions` (2 versions). |
| Initial Order Package | Baseline supply requisition logged in `purchase_orders` against contracted `supplier_price_lists`. |

## 2. Bespoke Metric Formulas & Operational Thresholds

- **Territory Activation Threshold**: Store assignment requires active agreement in `franchise_agreements` dated `2026-01-15` across 12 franchise entities.
- **Supply Order Minimum**: Purchase order commitment reads `purchase_orders.total_amount` ($4,520.00 across 16 orders; mean $282.50 per order).
- **Line Item Unit Cost**: replenishment order unit rates evaluate `purchase_order_lines.unit_price` ($97.20 across 48 lines, averaging $2.02).
- **Wholesale Price Tier Assignment**: Standard replenishment pulls catalog rates from `price_list_items.price` ($7,260.00 across 120 items; baseline average $60.50).

## 3. Configuration & Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `America/Los_Angeles` | Primary operating timezone in `stores` (20 stores total). | Yes |
| `2026-01-15` | Effective execution timestamp for active `franchise_agreements` (12 total). | Yes |
| `2026-08-01 02:00:00` | Baseline synchronization timestamp for `pos_software_versions` and contracts. | Yes |
| `0.14` .. `0.22` | Permissible roasting weight loss boundaries stored in `roast_profiles` (6 profiles). | Yes |

## 4. Reporting Caveats

- Operating register network consists of 18 `registers` tied to 18 `pos_terminal_configs`; raw POS polling tables (`pos_tickets_raw`, `pos_sync_errors`) contain 0 rows.
- Store f10 replenishments map across 3 `delivery_routes` and 8 `route_stops` served by 4 `fleet_vehicles` from 1 distribution center (`dc_locations`).
- Inventory replenishment orders from stores (`store_replenishment_orders`) contain 0 records; active operational wholesale procurement relies strictly on open purchase orders.
- Royalty calculations remain unposted (`royalty_statements` and `royalty_statement_lines` contain 0 rows).