# Franchise Onboarding Pack: Store F11 Reference

Territory charter, replenishment account, POS sync configuration, and store provisioning rules for franchisee store f11 as of simulation timestamp 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Onboarding Pack F11 | Setup profile for franchisee store f11 (item 11 of 12 packs in `franchisees`). |
| Territory Charter | Boundary and exclusivity rights mapped 1:1 in `franchise_territories` (12 rows total). |
| Agreement Window | Effective start date recorded in `franchise_agreements` (`2026-01-15`). |
| Supply Replenishment Account | Commercial billing record in `wholesale_accounts` (40 rows network-wide across 3 `wholesale_price_tiers`). |
| Terminal Node | Hardware unit logged in `registers` (18 rows total) configured via `pos_terminal_configs` (18 rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **Replenishment Purchase Order Minimum**: Base PO value = SUM(`purchase_order_lines.total_price`) across 48 lines; current average PO ticket is $282.50 across 16 rows.
- **Inventory Par Base**: Target on-hand unit threshold defined in `par_levels` (320 rows across 32 `storage_locations`).
- **POS Configuration Standard**: Each active register maps exactly 1 configuration profile from `pos_terminal_configs` on software releases in `pos_software_versions` (2 active rows).
- **Lease Baseline**: Annual property base rent derived from `leases` (26 rows, operational start `2025-01-01` to `2026-01-01`), averaging $1,744.23 against `properties` ($45,350.00 total across 26 properties).

## 3. Status Encodings

| Stored Value | Meaning | Counts in Reporting |
| --- | --- | --- |
| `America/Los_Angeles` | Primary operating store timezone recorded in `stores` (20 rows). | Yes |
| `2026-01-15` | Uniform execution date for all 12 `franchise_agreements`. | Yes |
| `2026-08-01 02:00:00` | Deployment timestamp for active `pos_software_versions` and commercial contracts. | Yes |

## 4. Reporting Caveats

- Operating tables `franchise_fee_schedules`, `royalty_statements`, `store_replenishment_orders`, and `pos_export_batches` contain 0 rows; do not perform inner joins on activity logs.
- Network register footprint totals 18 terminals across 20 stores; store f11 setup must verify register allocation before processing live sessions.
- Commercial supply pricing strictly pulls from 3 `wholesale_price_tiers` and 40 `wholesale_accounts`; retail catalog uses 3 `price_zones` and 120 `price_list_items`.