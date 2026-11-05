# Franchise Onboarding Pack: Store f04 (Item 4 of 12)

## Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Spatial exclusivity assignment in `franchise_territories` (12 total rows matching 12 `franchisees`). |
| Replenishment Account | Store ordering profile in `wholesale_accounts` (40 accounts across 3 `wholesale_price_tiers`). |
| POS Sync Config | Terminal network mapping in `pos_terminal_configs` (18 records) referencing `pos_software_versions` (2 versions). |
| Storage Location | Assigned back-of-house stocking bay in `storage_locations` (32 bays across system). |

## Setup Metrics & Thresholds

- **Wholesale Order Margin** = (`price_list_items.price` − `supplier_price_lists.unit_price`) ÷ `price_list_items.price`, verified across 120 price list items ($60.50 average) and 40 supplier price rows ($20.50 average).
- **Initial PO Allocation** = SUM(`purchase_orders.total_amount`) per store; 16 network POs established totaling $4,520.00 across 48 `purchase_order_lines`.
- **Register Provisioning Rate** = COUNT(`pos_terminal_configs.terminal_id`) ÷ store count; currently 18 configured terminals across 20 `stores`.
- **Par Level Baseline** = SUM(`par_levels.par_quantity`) across 320 configured SKU par rows for initial store inventory balancing.

## Status Encodings

| Stored Value | Category / Meaning | Active Setup |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone across all 20 `stores`. | Yes |
| `2026-01-15` | Effective start date on all 12 `franchise_agreements`. | Yes |
| `2026-08-01 02:00:00` | Baseline synchronization timestamp for `pos_software_versions` and contracts. | Yes |
| `Tier 1`–`Tier 3` | Pricing structures defined in `price_zones` (3 zones, $2.00 unit base). | Yes |

## Reporting Caveats

- System records 20 `stores` but only 18 active `registers` and 18 `pos_terminal_configs`; two store buildouts lack provisioned registers.
- All store replenishment runs dispatch from 1 distribution center (`dc_locations`) across 3 `delivery_routes` and 8 `route_stops`.
- Lease operational windows run from `2025-01-01` to `2026-01-01` across 26 lease agreements; do not treat missing post-2026 records as expired charters.
- Store replenishment lines and inventory movements currently register 0 rows as of simulation timestamp `2026-08-01 05:00:00`.