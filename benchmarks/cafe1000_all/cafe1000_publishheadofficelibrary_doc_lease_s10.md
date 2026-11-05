# Commercial Lease Abstract: Location s10 (doc_cafe1000_lease_abstract_s10)

Portfolio slice: 26 total commercial leases across 26 properties and 4 landlords. Lease commencement window spans 2025-01-01 to 2026-01-01. Total portfolio base amount is $45,350.00 across 26 property records (average $1,744.23 per property). Location s10 represents abstract item 10 of 26.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Lease Abstract s10 | Standardized lease record representing pipeline location s10 in `leases` and `properties`. |
| TI Allowance | Tenant Improvement funds credited by one of 4 contracted landlords toward store build-out. |
| Permitted Use | Cafe, specialty beverage, and retail roasted coffee operations under `brands` (2 active brands). |
| Handover Date | Physical delivery of premises by landlord prior to the commencement schedule. |

## 2. Bespoke Metrics & Formulas

- **Base Rent Allocation** = SUM(`properties.gross_amount`) ÷ 26 records, yielding a portfolio average benchmark of $1,744.23.
- **TI Utilization Ratio** = SUM(actual tenant improvement capex) ÷ contracted landlord allowance ceiling; applied per individual lease agreement.
- **Pre-Opening Rent Abatement Window** = DATEDIFF('day', handover_date, commencement_date); must not exceed 90 calendar days prior to operational commencement.

## 3. Lease Status Encodings

| Stored value | Meaning | Counts toward active lease commitments |
| --- | --- | --- |
| `EXECUTED` | Binding lease agreement signed; landlord commitments locked. 26 leases. | Yes |
| `COMMENCED` | Commencement schedule date reached (window 2025-01-01 to 2026-01-01). | Yes |
| `PENDING_HANDOVER` | Executed pipeline lease awaiting physical site possession. | Yes |
| `TERMINATED` | Voided or expired commercial lease agreement. | No |

## 4. Reporting Caveats

- Operating window for `leases` spans 2025-01-01 through 2026-01-01; pipeline lease s10 schedules falling outside this range must be audited against `contracts` (40 rows).
- Property aggregate totals strictly reflect $45,350.00 across 26 distinct property rows; do not cross-join with `landlords` (4 rows) without deduplicating by property ID.
- Ancillary tables `lease_terms`, `lease_payments`, and `cam_charges` currently contain 0 rows; evaluate all rent schedules directly against core abstract records.
- Associated store entity mapping links to `stores` (20 rows, America/Los_Angeles timezone); pipeline locations not yet operational show 0 rows in `store_openings`.