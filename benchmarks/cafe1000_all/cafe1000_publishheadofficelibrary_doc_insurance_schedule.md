# Insurance Schedule Operational Reference

Corporate insurance schedule across all operating units, covering 6 active policies recorded at 2026-08-01 02:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Coverage Limit | Maximum aggregate payable under a policy row in `insurance_policies`. |
| Scheduled Property | Physical premises covered under property endorsements across 26 properties. |
| Master Umbrella | Excess liability policy tier sitting above primary general liability and auto limits. |
| Retained Limit | Deductible threshold retained by the corporate parent before policy payout applies. |

## 2. Metrics & Thresholds

- **Total Scheduled Coverage** = SUM(`coverage_amount`) FROM `insurance_policies` = $22,500,000.00 across 6 active policies.
- **Mean Policy Value** = AVG(`coverage_amount`) FROM `insurance_policies` = $3,750,000.00.
- **Property Exposure Coverage** = SUM(`insurance_policies.coverage_amount`) WHERE coverage type is property ÷ SUM(`properties.amount` = $45,350.00); must maintain a ratio ≥ 1.00.
- **Fleet Liability Buffer** = Master commercial liability coverage divided by active fleet size (`fleet_vehicles` = 4); minimum threshold is $1,000,000 per vehicle.

## 3. Policy Encodings

| Stored value | Meaning | Counts toward coverage limit |
| --- | --- | --- |
| `ACTIVE` | Policy bound, funded, and in force as of 2026-08-01. 6 policies. | Yes |
| `BINDER` | Temporary binder active pending formal schedule issuance. 0 policies. | Yes |
| `EXPIRED` | Prior coverage period closed or superseded. 0 policies. | No |
| `CANCELLED` | Policy cancelled prior to scheduled expiration date. 0 policies. | No |

## 4. Reporting Caveats

- All 6 policy records reflect state as of `2026-08-01 02:00:00`; corporate umbrella covers 1 parent company, 2 brands, and 20 store locations.
- Aggregate insurance coverage of $22,500,000.00 must not be divided across store count (20) to compute store-level limits; schedule is evaluated at the legal entity level.
- Workers' compensation limits cover all 112 active employees; franchise operators (12 franchisees) must provide certificates naming the company as additional insured.
- Property policies explicitly cover 26 commercial lease locations tied to 4 primary landlords.