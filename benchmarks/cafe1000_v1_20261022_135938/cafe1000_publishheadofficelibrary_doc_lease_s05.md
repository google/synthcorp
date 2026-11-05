# Commercial Lease Abstract: Store s05 (Lease 5 of 26)

## Terminology

| Term | Definition |
| --- | --- |
| Base Rent | Fixed recurring rental obligation scheduled under `leases` and `properties`. |
| CAM Provision | Landlord common area maintenance expense allocated to leased premises. |
| Demised Premises | Dedicated physical retail footprint assigned to store `s05` within `properties`. |
| Landlord Entity | Counterparty holding legal title, selected from 4 records in `landlords`. |

## Lease Metrics & Formulas

- **Portfolio Average Monthly Rent** = SUM(`amount`) ÷ COUNT(`properties`) = $45,350.00 ÷ 26 = $1,744.23 across all 26 property records.
- **Annual Lease Base** = Monthly lease rate from `properties` × 12.
- **CAM Operational Allocation** = Tenant square footage percentage × Total building operating costs.
- **Corporate Lease Ratio** = Store `s05` obligations are recognized at 100% corporate expense, distinct from the 12 franchisee-operated units.

## Reporting Caveats

- The real estate portfolio consists of 26 `properties` and 26 `leases` across 4 `landlords`, with effective lease records dating from 2025-01-01 to 2026-01-01.
- Detailed sub-tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` currently contain 0 rows as of 2026-08-01 05:00:00; base abstract queries must reference `properties` and `leases` directly.
- Store `s05` is corporate-operated out of 20 total `stores`; 12 locations are governed by `franchise_agreements` where lease liabilities do not consolidate into corporate accounts.
- Total recorded gross amount for all 26 `properties` is $45,350.00 (average $1,744.23 per property).