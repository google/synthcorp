# Franchise Disclosure & Territorial Reference

Simulation snapshot as of 2026-08-01 05:00:00: 12 franchisees, 12 franchise agreements, 12 franchise territories, and 20 stores across 2 brands, 3 regions, and 6 districts.

## Terminology

| Term | Definition |
| --- | --- |
| Franchise Agreement | Binding operating contract in `franchise_agreements` linking an entity in `franchisees` to brand terms. |
| Franchise Territory | Protected operational allocation defined in `franchise_territories`; 12 active records. |
| Franchisee Entity | Commercial operator record in `franchisees`; 12 entities assigned across stores. |
| Disclosure Contract | Formal agreement document recorded in `contracts` (40 rows) with paired `contract_parties`. |

## Metrics & Formulas

- **Agreement Coverage** = COUNT(`franchise_agreements.agreement_id`) ÷ COUNT(`franchisees.franchisee_id`). Current baseline is 1.0 (12 agreements across 12 franchisees).
- **Territory Allocation Ratio** = COUNT(`franchise_territories.territory_id`) ÷ COUNT(`franchise_agreements.agreement_id`). Fixed at exactly 1.0 (12 territories across 12 agreements).
- **Store-to-Franchisee Density** = COUNT(`stores.store_id`) ÷ COUNT(DISTINCT `franchisees.franchisee_id`). Evaluates to 1.67 (20 stores across 12 franchisees).
- **District Store Concentration** = COUNT(`stores.store_id`) ÷ COUNT(`districts.district_id`). Evaluates to 3.33 (20 stores across 6 districts).

## Reporting Caveats

- Table `franchise_fee_schedules` contains 0 rows; standard royalty schedules cannot be joined from this table.
- Downstream tables `royalty_statements`, `royalty_statement_lines`, and `marketing_fund_contributions` contain 0 rows as of 2026-08-01 05:00:00.
- All 12 rows in `franchise_agreements` carry identical execution dates of 2026-01-15; filtering for agreements outside this date returns zero rows.
- Store operating records in `stores` operate within `America/Los_Angeles`; territorial sales queries must not adjust across timezones.