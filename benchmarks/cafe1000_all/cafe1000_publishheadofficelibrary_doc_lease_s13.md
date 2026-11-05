# Lease Abstract: Future Location s13 (Lease 13 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Permitted Use | Retail cafe operations, specialty beverage dispensing, and branded merchandise retail. |
| TI Allowance | Landlord contribution toward initial leasehold improvements and mechanical build-out. |
| Pipeline Lease | Executed agreement under `leases` without an active commissioned record in `stores`. |
| Pro-Rata Share | Tenant proportion of common area maintenance across 1 of 26 leased properties. |

## 2. Metrics & Thresholds

- **Portfolio Mean Rent Commitment** = SUM(`properties.amount`) ÷ COUNT(`properties.id`). Total portfolio obligation is $45,350.00 across 26 properties, averaging $1,744.23 per site.
- **Pipeline Expansion Index** = COUNT(`leases.id`) − COUNT(`stores.id`). Exactly 6 pipeline commitments remain unbuilt (26 leases vs. 20 active stores).
- **Execution Window Boundary** = Earliest `leases.start_date` (2025-01-01) to latest `leases.start_date` (2026-01-01).

## 3. Status Encodings

| Stored value | Meaning | Counts as operational store |
| --- | --- | --- |
| `PIPELINE` | Lease executed; pending site delivery, build-out, or licensing (6 leases). | No |
| `COMMENCED` | Property turned over to tenant; operational store active (20 leases). | Yes |
| `EXPIRED` | Lease term concluded without renewal (0 rows in `leases`). | No |

## 4. Reporting Caveats

- Location s13 belongs to the 6-site pipeline development tranche; it holds an executed lease among the 26 `properties` but has no corresponding row in `stores`.
- Landlord counterparty risk is distributed across exactly 4 distinct entities in `landlords` for all 26 leases.
- Zero rows exist in `lease_terms`, `lease_payments`, `cam_charges`, and `lease_renewals`; financial allocations must rely directly on `properties` valuation records.
- All operating hours and schedules apply strictly within the `America/Los_Angeles` timezone as defined across operational stores.