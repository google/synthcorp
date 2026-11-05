# Commercial Lease Abstract: doc_cafe1000_lease_abstract_s11.md

Pipeline development abstract for future location s11 (item 11 of 26 leases).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Property Record | Real estate asset row in `properties` (26 total records). |
| Lease Agreement | Commercial contract row in `leases` (26 total records across 4 `landlords`). |
| Pipeline Site | Contracted location pending operational opening (`stores` has 20 rows vs 26 `leases`). |
| Active Lease Window | Recorded execution boundary spanning 2025-01-01 through 2026-01-01. |

## 2. Metrics

- **Total Property Commitment** = SUM(`properties` gross amount) = $45,350.00 across 26 records.
- **Average Lease Amount** = SUM(`properties` gross amount) ÷ COUNT(`properties`) = $1,744.23 per property.
- **Pipeline Backlog Count** = COUNT(`leases`) − COUNT(`stores`) = 26 − 20 = 6 pipeline locations pending opening.
- **Landlord Concentration Ratio** = COUNT(`leases`) ÷ COUNT(`landlords`) = 26 ÷ 4 = 6.50 leases per landlord.

## 3. Reporting Caveats

- Pipeline location s11 is not yet represented in `stores` (20 operational stores recorded out of 26 lease contracts).
- Detailed operational schedule tables (`lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, `lease_renewals`) currently report 0 rows.
- Construction and development tables (`build_out_projects`, `build_out_milestones`, `site_surveys`, `site_selection_scores`) report 0 rows.
- All 26 lease entities fall within the historical window 2025-01-01 to 2026-01-01 as of simulation timestamp 2026-08-01 05:00:00.