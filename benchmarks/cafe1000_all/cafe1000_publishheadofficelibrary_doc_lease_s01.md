# Commercial Lease Abstract: Store s01 Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Lease Abstract | Documented terms in `leases` (item 1 of 26 leases) mapping store `s01` to its property record. |
| Base Rent Amount | Baseline property obligation tracked in `properties` (portfolio total $45,350.00 across 26 units). |
| CAM Provision | Operating expense recovery clause specified in commercial contract terms across 4 `landlords`. |
| Execution Window | Valid start period for active portfolio leases spanning `2025-01-01` to `2026-01-01`. |

## 2. Metric Formulas

- **Portfolio Mean Base Amount** = SUM(`properties.amount`) ÷ COUNT(`properties.id`), evaluating to $45,350.00 ÷ 26 = $1,744.23.
- **Landlord Account Concentration** = COUNT(`leases.id`) ÷ COUNT(DISTINCT `landlords.id`), averaging 26 leases across 4 landlords (6.5 ratio).
- **Active Store Coverage Ratio** = COUNT(DISTINCT `leases.id`) ÷ COUNT(`stores.id`), matching 26 leases against 20 store locations.

## 3. Status and Entity Encodings

| Stored value | Meaning | Counts toward commitments |
| --- | --- | --- |
| `s01` | Company store identifier operating in `America/Los_Angeles` | Yes |
| `properties` | Commercial real estate parcel (26 records; gross amount $45,350.00) | Yes |
| `landlords` | Entity holding legal property title (4 rows total) | Yes |
| `contracts` | Formal legal agreement wrapper (40 rows total as of 2026-08-01) | Yes |

## 4. Reporting Caveats

- `leases` contains 26 rows, but sub-tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` currently contain 0 rows.
- Detailed legal covenants are stored in `contracts`, `contract_parties`, and `contract_clauses` (40 rows each, timestamped `2026-08-01 02:00:00`).
- Store `s01` is governed by operational timezone `America/Los_Angeles`; the current system timestamp is `2026-08-01 05:00:00`.
- Do not query `build_out_projects`, `site_surveys`, or `site_selection_scores` for store `s01`; all contain 0 rows.