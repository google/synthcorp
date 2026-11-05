# Franchise Onboarding Pack: Store f01 Setup Charter

Operational charter and technical onboarding parameters for franchisee store f01 as of simulation timestamp 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Store f01 | Initial franchise operating unit under `stores` (estate size: 20 stores). |
| Territory Charter | Assigned boundary record in `franchise_territories` (1 of 12 agreement territories). |
| Supply Replenishment Account | Commercial billing link in `wholesale_accounts` mapped to 1 of 3 `wholesale_price_tiers`. |
| POS Terminal Node | Register hardware record mapped in `pos_terminal_configs` (18 estate registers total). |

## 2. Bespoke Metric Formulas and Thresholds

- **Replenishment PO Commitment** = SUM(`purchase_orders.total_amount`) across supplier orders (estate baseline: 16 purchase orders totaling $4,520.00, averaging $282.50).
- **Assigned Inventory Par Baseline** = COUNT(`par_levels.par_id`) allocated across 32 `storage_locations` (target: 320 total estate par records).
- **Wholesale Price Variance** = `price_list_items.price` evaluated against tier baseline (estate baseline: 120 items totaling $7,260.00, average $60.50).
- **Terminal Config Ratio** = COUNT(`pos_terminal_configs.config_id`) ÷ COUNT(`registers.register_id`); required threshold is exactly 1.0 (18 of 18 configured).

## 3. Status and Configuration Encodings

| Stored value | Meaning | Counts toward onboarding |
| --- | --- | --- |
| `America/Los_Angeles` | Mandatory store timezone configuration across all `stores`. | Yes |
| `2026-01-15` | Valid execution baseline date for all 12 `franchise_agreements`. | Yes |
| `2026-08-01 02:00:00` | Deployed software timestamp for `pos_software_versions` (2 versions). | Yes |
| `0` | Unposted operational rows in `store_replenishment_orders` and `pos_sync_errors`. | No |

## 4. Reporting Caveats

- All 12 `franchise_agreements` and `franchise_territories` share the effective timestamp 2026-01-15; store-specific activation date is determined by initial register heartbeats.
- Store f01 replenishment billing routes exclusively through `wholesale_accounts` (40 accounts across 3 price tiers); direct supplier purchase orders reside under the 16 core PO records.
- All store timestamps evaluate against timezone `America/Los_Angeles`.
- 58 total transactions executed across the network as of cutoff 2026-08-01 05:00:00.