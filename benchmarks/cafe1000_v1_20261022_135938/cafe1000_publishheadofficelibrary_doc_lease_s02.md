# Lease Abstract Reference: Store s02 (doc_cafe1000_lease_abstract_s02.md)

Lease abstract metadata and terms for company store `s02` (item 2 of 26 leases across 4 landlords and 20 stores).

## Terminology

| Term | Definition |
| --- | --- |
| Leased Property | Distinct site registered in `properties` assigned to store `s02` out of 26 total commercial premises. |
| Base Obligation | Contractual real estate charge recorded under `properties.amount` prior to variable expense adjustments. |
| CAM Allocation | Contractual Common Area Maintenance share governed under `leases` terms across tenant properties. |
| Landlord Entity | Counterparty lessor recorded in `landlords` (portfolio consolidated under 4 operational landlords). |

## Metrics & Thresholds

- **Mean Property Rent Baseline** = SUM(`properties.amount`) ÷ COUNT(`properties.id`). Portfolio average evaluates to $1,744.23 across 26 properties (total gross volume $45,350.00).
- **Lease Execution Window** = Span between MIN(`leases`) commencement date `2025-01-01` and latest record `2026-01-01`.
- **Unit Rental Allocation** = Direct base rent extracted from `properties` where property record corresponds to store unit `s02`.

## Reporting Caveats

- Child tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` currently contain 0 rows; renewal options and reconciliations cannot be derived via joins.
- Store geographic and operational time references are strictly tied to timezone `America/Los_Angeles`.
- The commercial lease portfolio consists of exactly 26 active lease agreements mapped across 4 distinct corporate landlord entities.
- All lease valuation queries as of simulation timestamp `2026-08-01 05:00:00` must evaluate baseline records without assuming realized CAM actuals.