# Franchise Onboarding Pack: Store F05

Operational parameters, POS sync configuration, replenishment accounts, and territory charter for franchisee store `f05` as of simulation timestamp 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Allocation in `franchise_territories` (12 total rows) granting exclusive operating rights to franchisee `f05`. |
| Supply Replenishment Account | Entity in `wholesale_accounts` (40 total rows) mapped across 3 `wholesale_price_tiers` for DC supply fulfillment. |
| POS Terminal Profile | Provisioned device profile in `pos_terminal_configs` (18 rows) tied to active POS software builds. |
| Initial Par Target | Target replenishment stock assigned in `par_levels` (320 rows) for store inventory locations. |

## 2. Bespoke Metrics & Thresholds

- **Base Replenishment Line Cost**: Average ticket in `purchase_order_lines` is $2.02 (SUM `gross_amount` = $97.20 across 48 rows).
- **Price List Coverage**: Calculated as `price_list_items` count (120 rows) ÷ `price_lists` count (3 rows) = exactly 40 items per list, averaging $60.50 per line ($7,260.00 total).
- **Standard Terminal Allocation**: Total network of 18 active `registers` mapped 1:1 to 18 `pos_terminal_configs` across 20 network stores.
- **Franchise Agreement Baseline**: Validated from `franchise_agreements` (12 rows) executing on boundary date 2026-01-15.

## 3. Configuration & Status Encodings

| Stored value | Meaning | Active in f05 Setup |
| --- | --- | --- |
| `pos_software_versions` (v1/v2) | 2 deployment builds timestamped 2026-08-01 02:00:00 | Yes |
| `price_zones` (Zone 1-3) | 3 regional pricing tiers ($2.00 average, $6.00 gross) | Yes |
| `wholesale_price_tiers` (3 tiers) | Replenishment wholesale tiers governing 40 accounts | Yes |
| `America/Los_Angeles` | Mandatory store timezone stored across `stores` table | Yes |

## 4. Reporting Caveats

- `purchase_orders` contains 16 rows totaling $4,520.00 executed entirely on 2026-08-01; no historical replenishment POs exist prior to this date.
- Store register telemetry is pending: `register_sessions`, `receipts`, and `pos_export_batches` currently contain 0 rows.
- Lease operations in `leases` (26 rows) span effective dates from 2025-01-01 to 2026-01-01; property portfolio base rent averages $1,744.23 over 26 properties ($45,350.00 gross).
- IT network assets for store f05 originate from the 78 tracked rows in `it_assets`, but zero active records exist in `asset_assignments`.