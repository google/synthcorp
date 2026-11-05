# Commercial Lease Abstract: Store s12 (Pipeline Item 12 of 26)

Lease abstract for pipeline development location s12, portfolio item 12 of 26 commercial property agreements.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Location s12 | Future pipeline store location within the 20-store footprint, localized to `America/Los_Angeles`. |
| Permitted Use | Operation of specialty retail coffee bar, whole bean packaging sales, and branded beverage service. |
| TI Allowance | Landlord capital contribution applied toward build-out milestones and qualified capex invoices. |
| Execution Window | Defined period for pipeline lease executions, spanning 2025-01-01 through 2026-01-01. |

## 2. Bespoke Metrics and Thresholds

- **Portfolio Property Obligation** = SUM(`properties.gross_amount`) across all 26 `properties` records; total commitment is $45,350.00.
- **Mean Property Rent Value** = `properties.gross_amount` ÷ COUNT(`properties.id`); benchmarked at exactly $1,744.23 across 26 properties.
- **Landlord Exposure Index** = COUNT(`leases.id`) ÷ COUNT(`landlords.id`); 26 leases distributed across 4 landlords (6.5 leases per landlord).
- **Capex Project Average** = SUM(`budget_lines.amount`) ÷ COUNT(`capex_projects.id`); 4 projects funded across $40,000.00 in total budget lines ($10,000.00 mean).

## 3. Reporting Caveats

- While 26 rows exist in `leases` (executed between 2025-01-01 and 2026-01-01), subordinate schedule tables `lease_terms`, `lease_payments`, and `cam_charges` currently contain 0 rows.
- Construction and site evaluation entities (`build_out_projects`, `build_out_milestones`, `site_surveys`, `site_selection_scores`) contain 0 rows as of 2026-08-01 05:00:00.
- Location s12 is a future development site; operational activation tables `store_openings`, `store_hours`, and `store_attributes` hold 0 rows.
- Legal covenants reference 40 rows in `contracts` and `contract_clauses` established 2026-08-01 02:00:00 across 4 registered landlords.