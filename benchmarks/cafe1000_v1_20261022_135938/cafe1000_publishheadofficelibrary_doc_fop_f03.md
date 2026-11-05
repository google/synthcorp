# Franchise Onboarding Pack: Store f03 Charter & Setup

Operational configuration for franchisee store f03 across territory charters, wholesale replenishment, and POS synchronizations as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Exclusive geographic assignment linking `franchise_territories` to `franchise_agreements` (effective 2026-01-15). |
| Replenishment Account | Entity in `wholesale_accounts` assigned to store f03 across 3 `wholesale_price_tiers` serviced via 1 DC location. |
| Terminal Sync Config | Parameter profile in `pos_terminal_configs` mapping hardware registers to `pos_software_versions` (2 versions active). |
| Par Inventory Threshold | Baseline stocking count in `par_levels` (320 enterprise rows) across 32 `storage_locations`. |

## 2. Metric Formulas & Thresholds

- **Replenishment Order Cost** = SUM(`purchase_order_lines.unit_price` × `purchase_order_lines.quantity`) for store orders; enterprise baseline averages $282.50 per order across 16 initial `purchase_orders` totaling $4,520.00.
- **Initial Inventory Par Level** = SUM(`par_levels.target_quantity`) across store storage locations; must not fall below safety par of 10 units per SKU.
- **Catalog Price Rate** = `price_list_items.price` evaluated per assigned zone in `price_zones` (enterprise total $7,260.00 across 120 items).
- **Insurance Coverage Minimum** = `insurance_policies.coverage_amount` ≥ $1,000,000.00; total active network policies sum to $22,500,000.00 across 6 policies.

## 3. Configuration & Status Encodings

| Stored value | Meaning | Counts toward active f03 setup |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone assigned to `stores.timezone`. | Yes |
| `TIER_1` | Primary supply price tier in `wholesale_price_tiers`. | Yes |
| `ACTIVE` | Executed legal status in `contracts` and `franchise_agreements`. | Yes |
| `PENDING_SYNC` | POS hardware profile staged in `pos_terminal_configs` awaiting register poll. | No |

## 4. Reporting Caveats

- All 12 franchise agreements and territory assignments share the unified execution timestamp `2026-01-15`.
- Store f03 POS sync logs remain unpopulated (`pos_sync_errors` and raw sync tables at 0 rows) until initial terminal cutover completes.
- Supplier catalog references pull exclusively from 40 active records in `supplier_price_lists` ($820.00 aggregate volume).
- Store local trading operates strictly under `America/Los_Angeles` timezone offset calculations.