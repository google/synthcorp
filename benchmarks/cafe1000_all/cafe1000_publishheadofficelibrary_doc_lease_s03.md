# Commercial Lease Abstract: Store s03 (doc_cafe1000_lease_abstract_s03.md)

Portfolio item 3 of 26 commercial leases, mapped to company store s03 and property record 3 across 4 landlords.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Property Record | Physical premises tracked in `properties` (26 total portfolio locations). |
| Lease Agreement | Executed contract in `leases` covering store operations between 2025-01-01 and 2026-01-01. |
| Base Rent | Fixed minimum recurring lease payment before operating expenses. |
| CAM Provision | Common Area Maintenance pass-through charges assessed pro-rata by the landlord. |
| Renewal Option | Contractual right to extend occupancy under specified notice periods. |

## 2. Metric Formulas and Thresholds

- **Portfolio Average Base Cost** = SUM(`properties`.amount) ÷ COUNT(`properties`.id). Baseline is $1,744.23 across 26 records ($45,350.00 total portfolio amount).
- **Monthly Net Commitment** = `base_rent` + `cam_charges` (derived from agreement abstract terms).
- **Pro-Rata CAM Share** = `store_sqft` ÷ `property_total_sqft`; applied to common operating expense assessments.

## 3. Entity and Category Allocations

| Stored Identifier | Operational Meaning | Record Count |
| --- | --- | --- |
| `leases` | Executed real estate contracts (window 2025-01-01 to 2026-01-01) | 26 |
| `properties` | Real estate locations portfolio-wide | 26 |
| `landlords` | Counterparty commercial property owners | 4 |
| `stores` | Active operating units (America/Los_Angeles timezone) | 20 |

## 4. Reporting Caveats

- Subsidiary execution tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows in current database state; contract financial values must be queried directly from `properties` and `leases`.
- 26 lease and property records cover all commercial agreements, while active operating units in `stores` total 20 rows.
- All store operations and abstract execution dates are anchored to the `America/Los_Angeles` operational window.