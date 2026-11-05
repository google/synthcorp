# Franchise Onboarding Pack: Store F02

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Spatial territory record in `franchise_territories` linked to agreement dated 2026-01-15. |
| Replenishment Account | Commercial billing record in `wholesale_accounts` mapped to one of 3 `wholesale_price_tiers`. |
| POS Terminal Config | Hardware profile in `pos_terminal_configs` mapping register hardware to 2 `pos_software_versions`. |
| Lease Schedule | Site premises baseline in `leases` tied to 26 network properties. |

## 2. Setup Thresholds & Metric Formulas

- **Wholesale Order Benchmark** = SUM(`purchase_orders.amount`) ÷ COUNT(`purchase_orders.id`); baseline is $282.50 across 16 executed purchase orders totaling $4,520.00.
- **Order Line Unit Average** = SUM(`purchase_order_lines.amount`) ÷ COUNT(`purchase_order_lines.id`); baseline is $2.02 across 48 lines.
- **Property Rent Target** = SUM(`properties.amount`) ÷ COUNT(`properties.id`); network average is $1,744.23 across 26 properties ($45,350.00 total).
- **POS Terminal Provisioning Ratio** = COUNT(`pos_terminal_configs`) ÷ COUNT(`registers`); network maintains 18 configurations across 18 registers (1:1 ratio).

## 3. Configuration & Status Encodings

| Stored value | Meaning | Active in onboarding |
| --- | --- | --- |
| `America/Los_Angeles` | Store operating timezone across all 20 store locations | Yes |
| `2026-01-15` | Baseline execution date for 12 `franchise_agreements` | Yes |
| `2026-07-15` | Setup deployment timestamp for 120 `equipment` units | Yes |
| `2026-08-01 02:00:00` | Synchronization baseline for `contracts` and `pos_software_versions` | Yes |

## 4. Reporting Caveats

- `store_replenishment_orders`, `shipments_to_stores`, and `stock_counts` contain 0 rows as of 2026-08-01 05:00:00; replenishment runs must reference `par_levels` (320 rows).
- Only 18 POS registers and configurations exist across 20 stores; store f02 terminal cutover requires verification of terminal assignment.
- `royalty_statements`, `royalty_statement_lines`, and `franchise_daily_sales_reports` have 0 records; sales reconciliation queries return empty sets.
- `franchise_fee_schedules` has 0 rows; fee terms defer directly to the 40 records in `contracts` and `contract_clauses`.