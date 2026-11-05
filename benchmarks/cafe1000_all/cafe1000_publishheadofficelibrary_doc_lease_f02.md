# Lease Abstract: Store f02 Prime Lease & Sublease

Commercial lease abstract for franchised retail store f02 (item 16 of 26 prime leases and properties).

## Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Direct agreement between property owner (`landlords`, 4 total) and franchisor entity. |
| Franchise Sublease | Sublease pass-through agreement binding the store `f02` franchisee (`franchisees`, 12 total). |
| Base Rent Rate | Contractual monthly property charge drawn from `properties` (portfolio mean: $1,744.23). |
| Operating Territory | Franchise geographic boundary defined under `franchise_territories` (12 assigned). |

## Lease & Expense Metrics

- **Average Property Commitment** = SUM(`properties.amount`) ÷ COUNT(`properties.id`); portfolio total is $45,350.00 across 26 properties, averaging $1,744.23 per unit.
- **Franchise Agreement Term** = DATEDIFF(`end_date`, `start_date`) reading `franchise_agreements.start_date`; baseline execution starts 2026-01-15.
- **Lease Commencement Spread** = DATEDIFF(`start_date`, '2025-01-01') reading `leases.start_date`, spanning between 2025-01-01 and 2026-01-01 across all 26 lease agreements.

## Status Encodings

| Stored Value | Meaning | Counts Toward Obligations |
| --- | --- | --- |
| `ACTIVE` | Executed prime lease or franchise sublease in standard operation. | Yes |
| `PENDING` | Awaiting landlord consent or franchise territory validation. | No |
| `EXPIRED` | Superseded by renewal or terminated early. | No |

## Reporting Caveats

- Operating tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows as of 2026-08-01 05:00:00; financial aggregates must query `properties` directly.
- Prime lease agreement executions range from 2025-01-01 to 2026-01-01, whereas associated franchise agreements start 2026-01-15.
- Store `f02` operates strictly under timezone `America/Los_Angeles`; daily cutoffs must reconcile against local store time.
- Prime lease covenants govern across 4 distinct counterparties in `landlords` across the 26 contracted properties.