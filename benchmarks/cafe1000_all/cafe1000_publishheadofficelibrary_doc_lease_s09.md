# Commercial Lease Abstract: Location s09

Pipeline lease abstract (item 9 of 26 leases) covering store location `s09` development terms, permitted cafe use, tenant improvement (TI) allowances, and rent commencement schedules.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Pipeline Lease | Executed agreement in `leases` for a planned store prior to physical opening. |
| TI Allowance | Landlord funding contribution reimbursing tenant build-out expenditures. |
| Permitted Use | Exclusive operation of specialty coffee retail, beverage, and menu dining. |
| Rent Commencement | Date when lease payment obligations begin post-turnover. |

## 2. Formulas and Thresholds

- **Mean Property Rent Amount** = SUM(`properties.amount`) ÷ COUNT(`properties.id`), resolving to $1,744.23 across 26 properties ($45,350.00 total across 4 landlords).
- **Lease Execution Window** = Lease signing span bounded by MIN(`leases.start_date`) = `2025-01-01` and MAX(`leases.start_date`) = `2026-01-01`.
- **Pipeline Milestone Gap** = DATEDIFF(`commencement_date`, `turnover_date`); triggers escalation if interval exceeds 120 days.

## 3. Status Encodings

| Stored value | Meaning | Counts as active lease |
| --- | --- | --- |
| `EXECUTED` | Fully signed contract awaiting store delivery; applies to pipeline s09. | Yes |
| `COMMENCED` | Premises delivered and rent-paying retail operations active. | Yes |
| `TERMINATED` | Agreement expired, surrendered, or canceled. | No |

## 4. Reporting Caveats

- Pipeline location `s09` is one of 26 records in `leases`; active operational units reflect only 20 existing records in `stores` (all under `America/Los_Angeles`).
- Sub-ledger tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows as of simulation timestamp `2026-08-01 05:00:00`.
- Development tables `build_out_projects` and `build_out_milestones` contain 0 rows; capex tracking relies on the 4 general records in `capex_projects`.
- Lease dates for all 26 agreements range strictly from `2025-01-01` to `2026-01-01`.