# Commercial Lease Abstract: Store f08 (Item 22 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Direct master lease agreement executed between 1 of 4 `landlords` and the company across 26 `properties`. |
| Franchise Sublease | Pass-through covenant assigning operational occupancy of store f08 to 1 of 12 `franchisees`. |
| Property Baseline | Portfolio commercial commitment recorded across 26 `properties` totaling $45,350.00. |

## 2. Metric Formulas

- **Portfolio Mean Property Value** = SUM(`properties.amount`) / COUNT(`properties.id`). Fixed at $1,744.23 across 26 property rows.
- **Prime Lease Span** = DATEDIFF(`leases.end_date`, `leases.start_date`). Evaluated strictly within operational boundaries 2025-01-01 to 2026-01-01.
- **Franchise Inception Horizon** = MIN(`franchise_agreements.start_date`). Fixed at 2026-01-15 across all 12 agreements.

## 3. Reporting Caveats

- All operational queries for store f08 and the remaining 19 `stores` must run within the `America/Los_Angeles` timezone.
- Portfolio totals exactly 26 `properties` and 26 `leases` controlled by 4 `landlords`; store f08 is lease item 22.
- The 40 `contracts`, 40 `contract_parties`, and 40 `contract_clauses` carry an initial state timestamp of 2026-08-01 02:00:00.
- Simulation ceiling is 2026-08-01 05:00:00; any records outside this timestamp must be excluded from sublease audits.