# Commercial Lease Abstract: Store s07 (doc_cafe1000_lease_abstract_s07.md)

Lease abstract for company store `s07`, representing lease item 7 of 26 across 4 landlords. Portfolio window covers 2025-01-01 to 2026-01-01.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Base Rent | Fixed contractual recurring rental amount specified in `leases`. |
| CAM | Common Area Maintenance expense share allocated per property footprint. |
| Portfolio Average | Mean baseline commitment across 26 properties ($1,744.23). |
| Abstract Schedule | Record of options, square footage, and terms tied to store `s07`. |

## 2. Bespoke Metrics & Formulas

- **Base Rent per Sq Ft** = `leases.base_rent_amount` ÷ `properties.square_footage`.
- **Property Allocation Ratio** = `properties.gross_amount` ÷ 45350.00 across the 26 portfolio properties.
- **CAM Variance** = (`cam_charges.actual_amount` − `cam_charges.budget_amount`) ÷ `cam_charges.budget_amount`; threshold review triggered at > 0.10.
- **Renewal Lead Time** = `lease_options.notice_deadline` − `CURRENT_DATE`; notice required ≥ 180 days prior to expiration.

## 3. Lease Status Encodings

| Stored value | Meaning | Counts toward lease liabilities |
| --- | --- | --- |
| `ACTIVE` | Executed and legally binding tenancy. | Yes |
| `OPTION_PENDING` | Extension option window open; decision unsubmitted. | Yes |
| `EXPIRED` | Term ended without renewal exercise. | No |
| `TERMINATED` | Early termination executed by mutual agreement. | No |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, child tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows; obligations must be queried from `leases` (26 rows) and `properties` (26 rows, $45,350.00 gross).
- All store operations and notice deadlines for store `s07` are evaluated in timezone `America/Los_Angeles`.
- Portfolio landlord concentration is limited to 4 unique entities across all 26 property assets.
- Lease agreements span commencement dates strictly between 2025-01-01 and 2026-01-01.