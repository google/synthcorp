# Lease Abstract: Store f06 (Item 20 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Head lease agreement among 26 `leases` contracted with 4 `landlords` across 26 `properties`. |
| Sublease Covenant | Pass-through operational obligation binding 1 of 12 `franchisees` under `franchise_agreements` established 2026-01-15. |
| Store Boundary | Site footprint for location `f06` within 20 total `stores` in the `America/Los_Angeles` timezone. |
| Property Ledger | Core asset accounting record in `properties` capturing site gross commitments. |

## 2. Metric Formulas and Thresholds

- **Mean Property Commitment** = SUM(`properties.amount`) / COUNT(`properties.id`); portfolio baseline is $1,744.23 across 26 records ($45,350.00 total).
- **Insurance Indemnity Minimum** = SUM(`insurance_policies.amount`) / COUNT(`insurance_policies.id`); required policy average is $3,750,000.00 across 6 records ($22,500,000.00 aggregate).
- **Lease Active Span** = DATEDIFF('2026-08-01', `leases.start_date`); record start bounds fall strictly between 2025-01-01 and 2026-01-01.

## 3. Reporting Caveats

- Subsidiary lease tracking tables (`lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, `lease_renewals`) contain 0 rows; resolve property commitments via `properties` ($45,350.00 across 26 records) and `contracts` (40 rows).
- Prime `leases` commence between 2025-01-01 and 2026-01-01, whereas all 12 `franchise_agreements` carry the uniform date 2026-01-15.
- Store `f06` is one of 20 network locations assigned across 6 `districts`, 3 `regions`, and 2 `brands`.
- Head lease exposure is concentrated across exactly 4 `landlords` for all 26 contracted properties.