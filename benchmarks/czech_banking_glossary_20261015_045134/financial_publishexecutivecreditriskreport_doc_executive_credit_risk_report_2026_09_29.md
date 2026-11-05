# Monthly Executive Credit Risk Assessment (2026-09)

Period ending `2026-09-29 18:00:00` (simulation state `2026-09-29 17:00:00`). Database state: 12 `district` rows, 200 `client` rows, 180 `account` rows, 53 `loan` rows (gross 3,967,382.00 CZK), 10,835 `trans` rows, and 24 `district_risk_monthly` rows.

## 1. Terminology & Encodings

| Term / Stored Value | Meaning | Counts / Usage |
| --- | --- | --- |
| `B`, `D` | Loan `status` in default or arrears (`bad_loans_bd`). | Numerator in SBLR; counts toward `loans_in_arrears`. |
| `N` | Client `employment_code` for unemployed status. | Counts toward `unemployed_clients`. |
| `PRIJEM` | Credit transaction `type` in `trans`. | Positive flow in NDI (excluding loan disbursements and `UROK`). |
| `VYDAJ`, `VYBER` | Debit/withdrawal transaction `type` in `trans`. | Negative flow in NDI (excluding `UVER`). |
| `UROK`, `UVER` | Transaction `k_symbol` for interest (`UROK`) and loan installments (`UVER`). | Excluded from NDI. |

## 2. Executive Metrics (`2026-09`)

- **Seasoned Bad Loan Ratio (SBLR)** = loans in status `B` or `D` (`bad_loans_bd` = 1) ÷ loans originated ≥ 90 days before the reporting date (`seasoned_loans_90d` = 40) = **0.025** (2.5%).
- **Net Deposit Inflow (NDI)** = `PRIJEM` credits (excluding loan disbursements and `UROK` interest) − `VYDAJ`/`VYBER` debits (excluding `UVER` installments) = **0.0 CZK** (`ndi_czk`).

## 3. District Credit Risk & Demographic Snapshot (`report_month = '2026-09'`)

| `district_id` | `district_name` | `region` | `running_loans` | `loans_in_arrears` | `outstanding_principal_czk` | `avg_account_balance_czk` | `unemployed_clients` | `avg_salary_czk` | `unemployment_rate` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Ostrava-mesto | north Moravia | 11 | 0 | 724864.0 | 60503.49 | 14 | 10673.0 | 6.43 |
| 10 | Liberec | Liberecky kraj | 6 | 0 | 425828.0 | 72353.06 | 0 | 9198.0 | 4.0 |
| 12 | Opava | Moravskoslezsky kraj | 5 | 0 | 311529.0 | 59970.83 | 0 | 8902.0 | 4.7 |
| 6 | Ceske Budejovice | Jihocesky kraj | 5 | 1 | 308300.0 | 59769.55 | 0 | 10045.0 | 1.7 |
| 7 | Hradec Kralove | Kralovehradecky kraj | 4 | 0 | 296499.0 | 52474.54 | 0 | 9425.0 | 2.5 |
| 5 | Olomouc | Olomoucky kraj | 3 | 0 | 264312.0 | 54836.04 | 0 | 8944.0 | 4.2 |
| 4 | Plzen-mesto | Plzensky kraj | 2 | 0 | 227300.0 | 63376.81 | 0 | 10787.0 | 2.1 |
| 8 | Pardubice | Pardubicky kraj | 3 | 0 | 185773.0 | 54117.65 | 0 | 9538.0 | 2.8 |
| 11 | Karvina | Moravskoslezsky kraj | 2 | 0 | 144534.0 | 47093.09 | 0 | 10177.0 | 7.7 |
| 3 | Brno-mesto | Jihomoravsky kraj | 1 | 0 | 89393.0 | 46539.77 | 0 | 9897.0 | 1.6 |
| 2 | Hl.m. Praha | Praha | 2 | 0 | 85739.0 | 55250.27 | 0 | 12541.5 | 0.6 |
| 9 | Zlin | Zlinsky kraj | 2 | 0 | 61031.0 | 39481.61 | 0 | 9624.0 | 2.3 |

## 4. Reporting Caveats

- `district_risk_monthly` (24 rows across 2 months) is a month-end district-grain snapshot; summing across `report_month` values multiplies active loan counts (`running_loans`) and `outstanding_principal_czk`. Always filter to a single `report_month` or query `view_current_month_district_risk_2026_09_29`.