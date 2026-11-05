# Franchise Onboarding Pack: Store f06 Setup

Operating charter and system integration profile for franchisee store `f06` within the 12-territory franchise network as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Allocation row in `franchise_territories` bound to agreement effective 2026-01-15. |
| Replenishment Account | Entity in `wholesale_accounts` mapped across 3 `wholesale_price_tiers` for DC supply orders. |
| Terminal Config | Record in `pos_terminal_configs` paired with deployed hardware in `registers`. |
| Central DC | Distribution node `dc_locations` (1 facility, 6 zones, 120 bins) fulfilling store supply. |

## 2. Metric Formulas and Thresholds

- **Wholesale Price Variance** = (`supplier_price_lists.price` − `price_list_items.price`) ÷ `supplier_price_lists.price`. Evaluated against the 3 standard price zones ($2.00 avg unit price tier).
- **Replenishment Target** = SUM(`par_levels.target_quantity`) across 32 `storage_locations`. Base setup configures 320 global par definitions.
- **Initial Register Quota** = COUNT(`registers.register_id`) per store. Network maintains 18 active registers across 20 stores; store `f06` is provisioned under `pos_software_versions` effective 2026-08-01 02:00:00.

## 3. Status and Entity Encodings

| Stored Value | Context / Meaning | Counts in Onboarding |
| --- | --- | --- |
| `America/Los_Angeles` | Timezone stored across all 20 `stores` records | Yes |
| `2026-01-15` | Execution date across all 12 `franchise_agreements` | Yes |
| `2026-08-01 02:00:00` | Baseline deployment timestamp for `contracts` and `pos_software_versions` | Yes |
| `Tier 1`–`Tier 3` | Assigned pricing band across 3 `price_zones` and 3 `wholesale_price_tiers` | Yes |

## 4. Reporting Caveats

- Downstream activity tables (`store_replenishment_orders`, `pos_export_batches`, `pos_tickets_raw`, `royalty_statements`) contain exactly 0 rows; do not join on sales transactions.
- All 18 register configurations map through `pos_terminal_configs`; unregistered temporary registers will not appear in reporting queries.
- Fleet logistics are restricted to 3 active `delivery_routes` and 8 `route_stops` served by 4 `fleet_vehicles`.
- Exactly 58 executed transactions exist across the system database at simulation cut-off 2026-08-01 05:00:00.