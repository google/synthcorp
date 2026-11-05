# Commercial Lease Abstract: Store f04 (Lease 18 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Master lease agreement between one of 4 `landlords` and corporate entity across 26 `properties`. |
| Sublease Covenant | Pass-through operational conditions binding franchised retail store `f04` under its franchise agreement. |
| Portfolio Property | A distinct site record in `properties` mapped across 20 retail `stores`. |
| Operating Market | Geographic operational boundary for store `f04` under timezone `America/Los_Angeles`. |

## 2. Bespoke Metrics & Thresholds

- **Portfolio Mean Rent**: Calculated as SUM(`amount`) / COUNT(`id`) from `properties`; equals $1,744.23 ($45,350.00 gross total across all 26 property records).
- **Lease Commencement Span**: Evaluated from `leases.start_date`; must fall strictly within the operational window of 2025-01-01 to 2026-01-01.
- **Franchise Agreement Alignment**: Store sublease covenants bind directly to `franchise_agreements`, where earliest and latest commencement records are 2026-01-15.

## 3. Reporting Caveats

- Ancillary lease ledger tables (`lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals`) contain 0 rows as of 2026-08-01 05:00:00; CAM and variable rent cannot be joined.
- The 26 commercial `leases` distribute across only 4 distinct `landlords` and 20 operational `stores`.
- Store `f04` is one of 12 franchised units; all 12 `franchise_agreements` and `franchise_territories` share the effective date 2026-01-15.
- All store scheduling and tenancy calculations must assume the `America/Los_Angeles` timezone without cross-region adjustments.