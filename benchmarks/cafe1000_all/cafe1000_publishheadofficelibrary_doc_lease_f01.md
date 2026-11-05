# Commercial Lease Abstract: Store f01 (doc_cafe1000_lease_abstract_f01.md)

## Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Head lease between business entity and one of 4 `landlords` across 26 `properties`. |
| Sublease Covenant | Franchise pass-through terms binding franchised store `f01` under its agreement. |
| Base Rent Obligation | Contracted property charge across 26 `leases` totaling $45,350.00. |
| Franchise Territory | Defined geographical operating grant assigned across 12 `franchise_territories`. |

## Metric Formulas

- **Mean Base Property Amount** = SUM(`properties.amount`) / COUNT(`properties.id`). Evaluates to $1,744.23 across 26 properties ($45,350.00 total).
- **Franchise Agreement Parity** = COUNT(`franchise_agreements.id`) / COUNT(`franchisees.id`). Baseline is exactly 1.0 (12 agreements across 12 franchisees, executed 2026-01-15).
- **Average Insurance Liability** = SUM(`insurance_policies.amount`) / COUNT(`insurance_policies.id`). Baseline is $3,750,000.00 across 6 policies ($22,500,000.00 total coverage).

## Status Encodings

| Stored value | Meaning | Counts toward lease obligation |
| --- | --- | --- |
| `ACTIVE` | Lease executed between 2025-01-01 and 2026-01-01 (item 15 of 26 leases). | Yes |
| `SUBLEASED` | Retail property subleased to franchisee for store `f01`. | Yes |
| `PENDING` | Incomplete covenant assignment or unexecuted amendment. | No |

## Reporting Caveats

- Tables `lease_payments`, `lease_terms`, and `cam_charges` currently contain 0 rows; cash accounting schedules cannot be derived from billing ledgers.
- Prime lease start dates span 2025-01-01 through 2026-01-01, whereas store `f01` franchise agreements took effect on 2026-01-15.
- Store `f01` operates in `America/Los_Angeles`; daily lease obligation boundaries must convert from UTC simulation timestamp `2026-08-01 05:00:00`.
- Only 12 of 20 total `stores` map to `franchise_agreements` and `franchise_territories`; the remaining 8 are non-franchised.