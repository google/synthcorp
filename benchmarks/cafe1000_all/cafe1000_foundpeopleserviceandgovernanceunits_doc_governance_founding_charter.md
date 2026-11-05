# Roast & Ritual — Enterprise Governance Reference

Operational state as of 2026-08-01 02:00:00 across 1 company, 2 brands, 3 regions, 6 districts, and 20 stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Operating Permit | Instrument in `permits_licenses` (16 records dated 2026-01-01) validating regulatory authority. |
| Franchise Agreement | Executed accord in `franchise_agreements` (12 records dated 2026-01-15) bound to 12 territories. |
| Property Lease | Real estate contract in `leases` (26 records, 2025-01-01 to 2026-01-01) across 4 landlords. |
| Managed Equipment | Hardware tracked in `equipment` (120 records dated 2026-07-15) under 4 service vendors. |

## 2. Metrics

- **Average Lease Rate** = SUM(`properties` gross amount) ÷ COUNT(`properties`) = $45,350.00 ÷ 26 = $1,744.23.
- **Purchase Order Average** = SUM(`purchase_orders` gross amount) ÷ COUNT(`purchase_orders`) = $4,520.00 ÷ 16 = $282.50 ($97.20 across 48 lines).
- **Gift Card Transaction Average** = SUM(`gift_card_transactions` gross amount) ÷ COUNT(`gift_card_transactions`) = $18,225.00 ÷ 480 = $37.97.
- **Catalog Item Baseline** = SUM(`products` gross amount) ÷ COUNT(`products`) = $482.25 ÷ 40 = $12.06.

## 3. Entity and Tier Encodings

| Stored entity | Tier / category count | Active population count | Counts in governance |
| --- | --- | --- | --- |
| `loyalty_tiers` | 3 tiers | 800 `loyalty_members` | Yes |
| `subscription_plans` | 3 plans | 1,200 `subscriptions` | Yes |
| `wholesale_price_tiers` | 3 tiers | 40 `wholesale_accounts` | Yes |
| `price_zones` | 3 zones | 120 `price_list_items` | Yes |

## 4. Reporting Caveats

- Functional modules for Customer Support (`cs_tickets`, `cs_agents`), HR Talent (`candidates`, `benefit_plans`), Identity (`user_accounts`, `access_roles`), and Legal/Tax (`legal_matters`, `tax_filings`) contain 0 rows; queries against these tables return empty sets.
- All 20 stores share a single operational timezone: `America/Los_Angeles`.
- All 12 franchise agreements share identical effective dates of `2026-01-15`.
- Simulation execution confirms exactly 20 total transactions completed across 18 registers.