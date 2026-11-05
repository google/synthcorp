# Monthly Executive Credit Risk Assessment — 2026-11

Period ending `2026-11-28 18:00:00` (simulation timestamp `2026-11-28 17:00:00`). Database state: 12 `district` rows, 200 `client` rows, 180 `account` rows, 65 `loan` rows, 21,500 `trans` rows, and 48 `district_risk_monthly` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `district_risk_monthly` | Month-end district-grain snapshot (`report_month = '2026-11'`, 12 rows per month). |
| `unemployed_clients` | Count of clients in the district where `employment_code = 'N'`. |
| `seasoned_loans_90d` | Loans originated at least 90 days before the reporting date (`46` in `2026-11`). |
| `bad_loans_bd` | Loans in status `'B'` or `'D'` (`3` in `2026-11`). |

## 2. Executive Metrics & Formulas (`2026-11`)

- **Seasoned Bad Loan Ratio (SBLR)** = `bad_loans_bd` (loans in status `'B'` or `'D'`) ÷ `seasoned_loans_90d` (loans originated ≥ 90 days prior to reporting date). For `2026-11`: `3 ÷ 46 = 0.06521739130434782` (6.52%).
- **Net Deposit Inflow (NDI)** = `PRIJEM` credits (excluding loan disbursements and `UROK` interest) − `VYDAJ`/`VYBER` debits (excluding `UVER` installments). For `2026-11`: `0.0` CZK.

## 3. Status & Category Encodings

| Stored value | Meaning | Counts in metric |
| --- | --- | --- |
| `'B'`, `'D'` | Loan status in arrears / default (`loan`) | Yes — SBLR numerator (`bad_loans_bd`) |
| `'N'` | Unemployed client (`employment_code`) | Yes — `unemployed_clients` |
| `'PRIJEM'` | Credit transaction (`trans`) | Yes — NDI positive leg |
| `'VYDAJ'`, `'VYBER'` | Debit/withdrawal transaction (`trans`) | Yes — NDI negative leg |
| `'UROK'` | Interest credit | No — excluded from NDI |
| `'UVER'` | Loan installment debit | No — excluded from NDI |

## 4. District Credit Risk Snapshot (`report_month = '2026-11'`)

| `district_id` | `district_name` | `region` | `running_loans` | `loans_in_arrears` | `outstanding_principal_czk` | `avg_account_balance_czk` | `unemployed_clients` | `avg_salary_czk` | `unemployment_rate` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Ostrava-mesto | north Moravia | 13 | 0 | 914252.0 | 111168.96 | 7 | 10673.0 | 13.21 |
| 2 | Hl.m. Praha | Praha | 2 | 0 | 74769.0 | 88625.62 | 0 | 12541.5 | 0.6 |
| 3 | Brno-mesto | Jihomoravsky kraj | 2 | 0 | 223872.0 | 118977.82 | 0 | 9897.0 | 1.6 |
| 4 | Plzen-mesto | Plzensky kraj | 4 | 1 | 362354.0 | 126978.98 | 0 | 10787.0 | 2.1 |
| 5 | Olomouc | Olomoucky kraj | 4 | 0 | 262598.0 | 96999.68 | 0 | 8944.0 | 4.2 |
| 6 | Ceske Budejovice | Jihocesky kraj | 4 | 2 | 266227.0 | 91077.57 | 0 | 10045.0 | 1.7 |
| 7 | Hradec Kralove | Kralovehradecky kraj | 4 | 0 | 273393.0 | 83408.73 | 0 | 9425.0 | 2.5 |
| 8 | Pardubice | Pardubicky kraj | 4 | 0 | 201041.0 | 100558.36 | 0 | 9538.0 | 2.8 |
| 9 | Zlin | Zlinsky kraj | 2 | 0 | 54045.0 | 63032.40 | 0 | 9624.0 | 2.3 |
| 10 | Liberec | Liberecky kraj | 7 | 0 | 520423.0 | 120177.53 | 0 | 9198.0 | 4.0 |
| 11 | Karvina | Moravskoslezsky kraj | 3 | 0 | 226697.0 | 96846.08 | 0 | 10177.0 | 7.7 |
| 12 | Opava | Moravskoslezsky kraj | 6 | 0 | 319497.0 | 97308.93 | 0 | 8902.0 | 4.7 |

## 5. Reporting Caveats

- `district_risk_monthly` is a month-end district-grain snapshot (48 rows across 4 months); summing across `report_month` values multiplies active loan counts (`running_loans`, `loans_in_arrears`, `outstanding_principal_czk`). Always filter to a single `report_month` or query `view_current_month_district_risk_2026_11_28`.
- All monetary columns (`outstanding_principal_czk`, `avg_account_balance_czk`, `avg_salary_czk`, `ndi_czk`) are quoted in CZK.