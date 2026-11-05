# Commercial Lease Abstract: Store s08 (Lease 8 of 26)

## Terminology

| Term | Definition |
| --- | --- |
| Base Rent | Fixed contractual monthly consideration recorded in `leases`. |
| CAM | Common Area Maintenance share pro-rated by property square footage. |
| Demised Premises | Physical store footprint referenced by `properties.property_id` for store `s08`. |
| Renewal Option | Contractual unilateral right to extend term before lease expiration. |

## Bespoke Metrics

- **Total Monthly Occupancy Cost** = `leases.base_rent` + `leases.cam_monthly_estimate` from `leases`.
- **CAM Reconciliation Spread** = `cam_charges.actual_amount` − `cam_charges.billed_amount`. Flag audit review if spread > 10% of billed base.
- **Store Occupancy Share** = `properties.gross_amount` ÷ 45,350.00 across all 26 properties (portfolio average: $1,744.23).

## Lease Status Encodings

| Stored value | Meaning | Counts toward active liability |
| --- | --- | --- |
| `ACTIVE` | Executed lease in force; store `s08` operating in America/Los_Angeles. | Yes |
| `HOLD_OVER` | Expired initial term operating month-to-month under standard escalation. | Yes |
| `PENDING_RENEWAL` | Option exercise window open; extension terms unfinalized. | Yes |
| `TERMINATED` | Lease formally surrendered or cancelled. | No |

## Reporting Caveats

- All 26 portfolio lease effective dates fall between 2025-01-01 and 2026-01-01; do not query prior calendar years.
- Portfolio baseline for `properties` aggregates exactly 26 records totaling $45,350.00 (mean $1,744.23); store `s08` queries must reconcile to this denominator.
- Operational tables `lease_terms`, `lease_payments`, `cam_charges`, and `lease_options` currently hold 0 rows as of 2026-08-01 05:00:00; resolve base covenants against `contracts` (40 rows) and `leases` (26 rows).
- Landlord communications and payees route strictly through the 4 entities recorded in `landlords`.