# Legal Contract Review Policy & Operational Thresholds

Head office review policy governing commercial leases, franchise agreements, and supplier indemnification across 40 contracts, 26 leases, and 12 franchise agreements as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Lease Schedule | Active row in `leases` tied to a managed property in `properties` (26 rows total). |
| Amendment Workflow | Approval protocol modifying terms in `franchise_agreements` (12 operating agreements). |
| Indemnification Clause | Mandatory risk-allocation entry stored in `contract_clauses` across 40 registered contracts. |
| Coverage Mandate | Required liability baseline verified against `insurance_policies` ($22,500,000.00 total coverage). |

## 2. Thresholds & Bespoke Formulas

- **Commercial Lease Gross Cap**: Maximum permitted commitment across portfolio is $45,350.00 (average property commitment: $1,744.23 across 26 properties). Leases exceeding $1,744.23 require CFO pre-clearance.
- **Lease Execution Period**: Valid start dates strictly span `leases` window 2025-01-01 to 2026-01-01. Any agreement starting outside this range requires an extraordinary board waiver.
- **Franchise Agreement Amendment Gate**: 100% of the 12 `franchise_agreements` executed on 2026-01-15 require Head Legal sign-off for fee schedule or territory adjustments in `franchise_territories`.
- **Indemnification Floor**: Supplier contracts must maintain insurance coverage backing of $3,750,000.00 per policy (calculated as $22,500,000.00 total across 6 `insurance_policies`).

## 3. Contract & Lease Governance Encodings

| Stored Scope / Table | Monitored Volume | Verification Rule | Counts Toward Active Risk |
| --- | --- | --- | --- |
| `contracts` | 40 rows | Earliest baseline timestamp `2026-08-01 02:00:00`. | Yes |
| `contract_parties` | 40 rows | Must match exactly 1:1 with registered `contracts`. | Yes |
| `contract_clauses` | 40 rows | Must include explicit indemnification provisions. | Yes |
| `leases` | 26 rows | Commercial commitments across 4 distinct `landlords`. | Yes |

## 4. Reporting Caveats

- All 40 `contracts` and 40 `contract_clauses` hold an identical operational timestamp of `2026-08-01 02:00:00`; do not filter intra-day.
- Lease commitments apply only to the 4 recognized entities in `landlords` managing the 26 sites in `properties`.
- Exactly 12 `franchisees` map to 12 `franchise_agreements` and 12 `franchise_territories`; unassigned territory queries return zero rows.
- Table `contract_renewals` contains 0 rows; all renewals must be processed via new records in `contracts`.