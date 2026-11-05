# Real Estate and Lease Policy Reference

Operational state as of 2026-08-01 05:00:00 across 26 properties, 26 leases, 4 landlords, and 20 stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| CAM Reconciliation | Annual settlement of common area maintenance costs; currently unbilled (0 rows in `cam_charges`). |
| Property Valuation Base | Portfolio total committed property amount of $45,350.00 across 26 records. |
| Inception Window | Valid execution window for active leases, spanning 2025-01-01 to 2026-01-01. |
| Surplus Lease Reserve | The 6 unassigned lease holdings (26 leases against 20 operational store locations). |

## 2. Bespoke Metrics & Underwriting Thresholds

- **Mean Property Rent Baseline** = SUM(`properties.amount`) ÷ COUNT(`properties.id`); benchmark is $1,744.23 per site across 26 properties ($45,350.00 gross).
- **Lease-to-Store Saturation** = COUNT(`leases.id`) ÷ COUNT(`stores.id`); portfolio operates at 1.30 (26 leases to 20 stores).
- **Landlord Exposure Index** = COUNT(`leases.id`) ÷ COUNT(`landlords.id`); portfolio average is 6.50 leases per landlord across 4 landlords.
- **Mandatory Property Coverage** = SUM(`insurance_policies.amount`) ÷ COUNT(`insurance_policies.id`); minimum average of $3,750,000.00 per policy across 6 active contracts ($22,500,000.00 total).

## 3. Reporting Caveats

- Operating property expense tables (`cam_charges`, `lease_terms`, and `lease_payments`) contain 0 rows; operating CAM reconciliation queries return empty sets.
- Capital expenditure and development pipeline tables (`build_out_projects`, `build_out_milestones`, `site_surveys`, and `site_selection_scores`) contain 0 records.
- All 20 operating store real estate units are located strictly within the `America/Los_Angeles` timezone.
- All 26 lease agreement records fall strictly within commencement dates from 2025-01-01 to 2026-01-01.