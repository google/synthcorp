# Franchise Onboarding Pack: Store f09 Configuration

Franchise unit f09 operating configuration, covering territory charter, wholesale replenishment, POS terminal provisioning, and initial network requirements as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Authorized geographic boundary defined in `franchise_territories` (12 total network territories). |
| Agreement Baseline | Terms governed under `franchise_agreements` executed on 2026-01-15. |
| Replenishment Account | Commercial ordering profile linked via `wholesale_accounts` (40 accounts across network). |
| Terminal Node | Hardware register assigned in `registers` mapped to `pos_terminal_configs`. |

## 2. Bespoke Metrics & Thresholds

- **Territory Exclusivity Radius**: Calculated from `franchise_territories` boundary coordinates; flags collision if distance between store coordinates in `stores` is < 3.0 miles.
- **Wholesale Price Variance**: `(price_list_items.price - supplier_price_lists.unit_cost) / supplier_price_lists.unit_cost` evaluated against `wholesale_price_tiers` (3 tiers active).
- **Par Level Coverage**: `COUNT(par_levels.par_level_id) / 320` across 32 `storage_locations`; must equal 1.00 prior to opening authorization.
- **POS Sync Latency**: Timestamp difference between `pos_terminal_configs.updated_at` and `registers.created_at`; exceeds alert threshold if > 120 seconds.

## 3. Configuration & Status Encodings

| Stored value | Meaning | Counts toward active fleet |
| --- | --- | --- |
| `America/Los_Angeles` | Store operating timezone set in `stores` (20 stores total). | Yes |
| `TIER_1` to `TIER_3` | Wholesale pricing tier code in `wholesale_price_tiers` (3 tiers). | Yes |
| `VER_2_0` | Qualified POS client build in `pos_software_versions` (2 releases). | Yes |
| `ZONE_A` | Pricing assignment in `price_zones` (3 zones, $6.00 zone aggregate). | Yes |

## 4. Reporting Caveats

- While network registers total 18 units across `registers` and `pos_terminal_configs`, total network store count is 20, leaving two non-provisioned pipeline locations.
- Wholesale ordering catalog for f09 contains exactly 40 mapped products across 120 `price_list_items` spanning the 3 price lists.
- Equipment provisioning records are fixed as of 2026-07-15 across 120 items in `equipment`.
- Store leases in `leases` span execution dates from 2025-01-01 to 2026-01-01; f09 onboarding queries must join `properties` ($1,744.23 average ticket across 26 properties) rather than store direct identifiers.