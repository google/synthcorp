# Commercial Lease Abstract: Store f03 (Item 17 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Master tenancy agreement between one of 4 `landlords` and corporate entity across 26 `properties`. |
| Franchise Sublease | Covenants subleasing retail premises to franchisee for store `f03` among 12 `franchisees`. |
| Contract Head | Record in `contracts` (40 rows, 40 `contract_parties`, 40 `contract_clauses`) governing legal terms. |
| Operating Zone | Store market territory governed under `America/Los_Angeles` operational jurisdiction. |

## 2. Bespoke Metrics & Thresholds

- **Portfolio Property Obligation** = SUM(`amount`) across all 26 `properties`; equals $45,350.00.
- **Mean Property Rent** = AVG(`amount`) across `properties`; baseline is $1,744.23 per property unit.
- **Prime Lease Inception Window** = Operational range spanning 2025-01-01 through 2026-01-01 across `leases`.
- **Franchise Agreement Alignment** = All 12 `franchise_agreements` anchor to execution date 2026-01-15.

## 3. Lease Status Encodings

| Stored value | Meaning | Counts toward lease commitment |
| --- | --- | --- |
| `ACTIVE` | Executed prime lease or active sublease in force. | Yes |
| `PASS_THROUGH` | Operating covenant directly assigned to franchisee for store `f03`. | Yes |
| `PENDING_REVIEW` | Contract clause drafted but awaiting final landlord countersignature. | No |
| `EXPIRED` | Lease term ended without exercise of renewal options. | No |

## 4. Reporting Caveats

- Out of 26 `leases` and 26 `properties`, abstract item 17 maps specifically to franchised unit `f03`.
- Transactional billing tables (`lease_payments`, `cam_charges`, `lease_options`, `lease_renewals`) contain 0 rows; base rent derives from `properties`.
- All 12 `franchise_agreements` carry the unified baseline date 2026-01-15 rather than varying store-by-store dates.
- Operational store timing resolves strictly to `America/Los_Angeles` as logged in `stores`.