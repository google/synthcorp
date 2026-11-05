# Commercial Lease Abstract: Store f09 (doc_cafe1000_lease_abstract_f09.md)

Lease abstract item 23 of 26 portfolio leases, governing commercial premises and franchise sublease terms for retail store f09.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Master lease agreement between 1 of 4 `landlords` and the operating entity across 26 `leases`. |
| Sublease Covenant | Pass-through operational covenant binding franchisee store `f09` under `franchise_agreements`. |
| Property Rent Baseline | Gross monthly rent base across 26 `properties`, totalling $45,350.00 across the portfolio. |

## 2. Bespoke Metric Formulas and Thresholds

- **Portfolio Mean Rent Baseline** = SUM(`properties.gross_revenue`) ÷ COUNT(`properties.id`), returning exactly $1,744.23 across 26 properties.
- **Required Insurance Threshold** = SUM(`insurance_policies.amount`) ÷ COUNT(`insurance_policies.id`), fixing mandatory coverage at $3,750,000.00 ($22,500,000.00 total across 6 policies).
- **Franchise Agreement Allocation** = COUNT(`franchise_agreements.id`) ÷ COUNT(`franchisees.id`), verifying 1:1 coverage with 12 franchise agreements across 12 franchisees.

## 3. Status Code and Operational Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone across all 20 `stores`, including store f09. | Yes |
| `2025-01-01` | Earliest portfolio commencement date across `leases`. | Yes |
| `2026-01-01` | Latest prime lease commencement date recorded across 26 `leases`. | Yes |
| `2026-01-15` | Universal execution date across all 12 `franchise_agreements`. | Yes |

## 4. Reporting Caveats

- `leases` and `properties` contain 26 records, but detail tables `lease_terms`, `lease_payments`, and `cam_charges` currently contain 0 rows as of 2026-08-01 05:00:00.
- Store f09 is one of 12 franchised units; do not query company-operated schedules for its pass-through obligations.
- Total portfolio property gross amount stands at $45,350.00; do not impute unlisted ancillary fees.
- All 40 `contracts`, `contract_parties`, and `contract_clauses` share an execution timestamp of 2026-08-01 02:00:00.