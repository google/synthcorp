# Treasury and Intercompany Policy Reference

Operational standards for cash sweeps, credit facilities, intercompany royalty settlements, and debt amortization as of simulation timestamp 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Sweep Target | Target end-of-day operational balance in primary operating bank account before zero-balance pooling. |
| Intercompany Royalty | Contractual fee billed across `legal_entities` pursuant to active `intercompany_agreements`. |
| Facility Limit | Total committed borrowing capacity under corporate debt and credit facility agreements. |
| Amortization Schedule | Periodic principal and interest due dates recorded in `loan_schedules`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Amortization Obligation** = `SUM(loan_schedules.principal_amount + loan_schedules.interest_amount)`; total scheduled debt service across 2 records is $15,000.00 (average $7,500.00).
- **Scheduled Facility Draw** = Net active debt principal drawn from `loans`; evaluates 2 records effective 2026-08-01.
- **Intercompany Settlement Due** = Unsettled balance across `intercompany_agreements` (2 agreements active across 3 `legal_entities`).
- **Fixed Asset Carrying Impact** = `depreciation_schedules.depreciation_amount` across 4 active fixed assets, totaling $7,950.00 (mean $1,987.50).

## 3. Treasury Status Encodings

| Stored value | Meaning | Settled / Active |
| --- | --- | --- |
| `ACTIVE` | Operational contract or credit facility currently in force (e.g. `intercompany_agreements`, `insurance_policies`). | Yes |
| `SCHEDULED` | Debt payment milestone due on contractual date (e.g. `loan_schedules` due 2026-08-31). | No |
| `EXECUTED` | Treasury sweep or intercompany transaction cleared against GL cash accounts. | Yes |

## 4. Reporting Caveats

- Operating accounts are currently tracked across 1 record in `bank_accounts`; sweep reconciliations reflect single-pool treasury structure.
- `fx_rates` contains 1 spot rate dated 2026-08-01; cross-currency conversions must use this rate without extrapolation.
- Total executed transactions across the simulation run stand at 58; `intercompany_transactions` contains 0 rows prior to monthly close.
- Loan amortization runs monthly; the earliest and latest schedule record in `loan_schedules` matures on 2026-08-31.