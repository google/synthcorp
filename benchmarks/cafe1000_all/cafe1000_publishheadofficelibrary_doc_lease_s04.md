# Commercial Lease Abstract: Store S04

## 1. Terminology

| Term | Definition |
| --- | --- |
| Abstract Item 04 | Record 4 of 26 leases in `leases`, indexing company store s04. |
| Base Rent | Contracted fixed periodic fee recorded under `leases` across 4 landlords. |
| CAM Provision | Common Area Maintenance recovery terms governing shared operational property costs. |
| Leased Premises | Dedicated commercial retail space allocated to store s04 within `properties`. |

## 2. Lease Metrics & Formulas

- **Portfolio Property Average** = SUM(`properties.amount`) / COUNT(`properties.id`), yielding $1,744.23 across 26 records ($45,350.00 portfolio total).
- **Lease Execution Window** = Span between MIN(`leases.start_date`) (2025-01-01) and MAX(`leases.start_date`) (2026-01-01).
- **Contract Coverage** = COUNT(`contracts.id`) = 40 rows paired 1:1 with `contract_parties` (40 rows) and `contract_clauses` (40 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward lease commitments |
| --- | --- | --- |
| `ACTIVE` | Executed active commercial lease agreement for store s04 | Yes |
| `PENDING_RENEWAL` | Formal extension or renewal option in notice window | Yes |
| `EXPIRED` | Concluded lease term without renewal execution | No |
| `TERMINATED` | Premature lease surrender or cancellation | No |

## 4. Reporting Caveats

- Downstream execution tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` have 0 rows; analytical calculations must pull directly from `leases` (26 rows) and `properties` (26 rows).
- Operating timezone for store s04 and all 20 network stores is `America/Los_Angeles`.
- Entity associations map across 4 commercial landlords and 26 properties; item s04 represents one unit of 20 total operational stores.
- Contract terms reference execution timestamp `2026-08-01 02:00:00` across all 40 agreement rows.