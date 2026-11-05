# Commercial Lease Abstract: Store f11 (Lease 25 of 26)

## Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Primary real estate commitment in `leases` covering real property parcels. |
| Sublease Covenant | Pass-through operational obligation binding franchisee store f11 under `franchise_agreements`. |
| Portfolio Property | Real estate parcel recorded in `properties` (26 total locations across 4 `landlords`). |

## Bespoke Metric Formulas

- **Mean Property Rent** = SUM(`amount`) ÷ COUNT(`properties`). Total portfolio sum is $45,350.00 across 26 properties, yielding exactly $1,744.23 per property.
- **Lease Portfolio Coverage** = COUNT(`leases`) ÷ COUNT(`properties`). Evaluates to 26 ÷ 26 (1.00 ratio).
- **Lease Commencement Window** = Range between MIN(`start_date`) and MAX(`start_date`) in `leases`, spanning 2025-01-01 to 2026-01-01.
- **Franchise Agreement Alignment** = Store f11 sublease execution date evaluated against franchise baseline date 2026-01-15 in `franchise_agreements`.

## Reporting Caveats

- Child tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` have 0 rows; aggregate financial queries must read `properties` and `leases`.
- 4 entities exist in `landlords` across 26 `properties`; do not assume 1:1 property-to-landlord cardinality.
- Store f11 is one of 20 total `stores` distributed across 12 `franchisees` and 12 `franchise_agreements` executed on 2026-01-15.
- All 40 `contracts`, `contract_parties`, and `contract_clauses` are recorded as of 2026-08-01 02:00:00 relative to snapshot timestamp 2026-08-01 05:00:00.