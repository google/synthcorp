# Commercial Lease Abstract: Store f07

Reference abstract for prime lease item 21 of 26 and franchise sublease covenants for retail store `f07`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Contract between prime landlord (1 of 4 `landlords`) and tenant entity covering 26 `properties`. |
| Franchise Sublease | Pass-through covenant assigning store `f07` to property item 21 under franchise agreement dated 2026-01-15. |
| Portfolio Base Rent | Baseline property amount recorded in `properties`, totaling $45,350.00 across 26 records. |
| Operating Store | Operating unit registered in `stores` (20 total stores) localized to `America/Los_Angeles`. |

## 2. Metric Formulas

- **Base Monthly Rent** = `properties.amount` for the selected property record (portfolio mean: $1,744.23 across 26 properties).
- **Lease Active Span** = Duration between `leases.start_date` and `leases.end_date` within the table boundary 2025-01-01 to 2026-01-01.
- **Franchise Sublease Coverage** = Matching store record to `franchise_agreements` (12 total agreements, dated 2026-01-15) and `franchise_territories` (12 rows).
- **Landlord Exposure Ratio** = Count of `leases` (26 total) divided across the 4 distinct entities in `landlords`.

## 3. Reporting Caveats

- `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows; CAM and payment reconciliations cannot be derived from lease subledgers.
- Prime lease agreement bounds in `leases` span 2025-01-01 through 2026-01-01, while all 12 `franchise_agreements` start on 2026-01-15.
- All 20 locations in `stores` report in timezone `America/Los_Angeles`; date conversions must use Pacific time.
- Total executed transactions across the entire simulation environment currently stand at 58.