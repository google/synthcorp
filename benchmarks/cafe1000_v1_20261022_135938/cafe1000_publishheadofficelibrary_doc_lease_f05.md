# Commercial Lease Abstract: Retail Store f05 (Lease 19 of 26)

## Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Master commercial property lease contract between landlord and parent company covering site `f05`. |
| Sublease Covenant | Pass-through operational conditions linking retail store `f05` to a franchise agreement. |
| Master Property | Distinct real estate parcel recorded in `properties` (26 total across 4 landlords). |
| Lease Schedule | Primary tenancy window recorded in `leases` covering effective dates 2025-01-01 through 2026-01-01. |

## Rent and Covenants Metrics

- **Average Property Baseline Valuation** = SUM(`properties.gross_amount`) ÷ COUNT(`properties.id`); yields $1,744.23 against the portfolio gross of $45,350.00 across 26 records.
- **Franchise Agreement Baseline** = COUNT(`franchise_agreements.id`) ÷ COUNT(`franchisees.id`); equals 1.0 (exactly 12 agreements for 12 franchisees, dated 2026-01-15).
- **Lease Portfolio Coverage** = COUNT(`leases.id`) ÷ COUNT(`properties.id`); exactly 1.0 (26 leases mapped across 26 property records).
- **Network Store Footprint** = Exactly 20 operational store records registered under `America/Los_Angeles` timezone coverage.

## Reporting Caveats

- Operating store `f05` evaluates all timestamps in `America/Los_Angeles`; operational simulation cutoff is 2026-08-01 05:00:00.
- Auxiliary financial tables `lease_terms`, `lease_payments`, and `cam_charges` currently contain 0 rows; calculations must rely on `properties` valuation.
- Renewal analysis cannot be executed via SQL as both `lease_renewals` and `lease_options` contain 0 records.
- All 12 records in `franchise_agreements` share the execution date 2026-01-15, while parent `leases` start dates range from 2025-01-01 to 2026-01-01.