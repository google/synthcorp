# Commercial Lease Abstract — Store f12 (Lease 26 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Master commercial real estate lease contracted with one of 4 prime `landlords`. |
| Sublease Covenant | Pass-through operational obligation binding franchisee `f12` under `franchise_agreements`. |
| Property Valuation | Base valuation recorded in `properties` (portfolio total $45,350.00 across 26 properties). |
| Lease Term | Contract duration in `leases`, commencing between 2025-01-01 and 2026-01-01. |

## 2. Metric Formulas and Thresholds

- **Mean Property Obligation** = SUM(`properties.amount`) ÷ COUNT(`properties.id`). Portfolio mean is exactly $1,744.23 across 26 records.
- **Franchise Agreement Effective Date** = Bound to operational window start `franchise_agreements.effective_date = '2026-01-15'`.
- **Mandatory Insurance Coverage** = SUM(`insurance_policies.amount`) ÷ COUNT(`insurance_policies.id`). Baseline average coverage is $3,750,000.00 across 6 active policies totaling $22,500,000.00.

## 3. Reporting Caveats

- `lease_terms`, `lease_payments`, and `cam_charges` currently contain 0 rows; rental rate queries must resolve against `properties` amount fields.
- Total portfolio contains 26 `properties` and 26 `leases` across 4 `landlords`, supporting 12 `franchisees` and 20 `stores`.
- All retail store operational timestamps and business day schedules operate strictly under timezone `America/Los_Angeles`.
- Simulation state snapshot is frozen at `2026-08-01 05:00:00`; downstream sublease royalty calculations cannot assume closed period statement rows in `royalty_statements` (0 rows).