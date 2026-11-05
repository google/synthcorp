# Monthly Executive Credit Risk Assessment — 2026-10

Period ending `2026-10-29 18:00:00` (simulation state `2026-10-29 17:00:00`). Covers 12 districts, 200 clients, 180 accounts, 60 total loans (gross 4,576,753.00 CZK), and 16,175 transactions.

## 1. Terminology & Metrics

| Term | Definition |
| --- | --- |
| `SBLR` | Seasoned Bad Loan Ratio: loans in status `'B'` or `'D'` ÷ loans originated ≥ 90 days before reporting date. |
| `NDI` | Net Deposit Inflow: `PRIJEM` credits (excluding loan disbursements and `UROK` interest) minus `VYDAJ`/`VYBER` debits (excluding `UVER` installments). |
| `unemployed_clients` | Clients in district with `employment_code = 'N'`. |

- **2026-10 SBLR** = `0.1` (`bad_loans_bd` = 4 ÷ `seasoned_loans_90d` = 40).
- **2026-10 NDI** = `0.0` CZK (`ndi_czk`).

## 2. Status & Transaction Encodings

| Stored value | Meaning | Counts in KPI |
| --- | --- | --- |
| `'B'`, `'D'` | Loan status: bad / in arrears (`loans_in_arrears`, `bad_loans_bd`) | Yes (`SBLR` numerator) |
| `'N'` | Client `employment_code`: unemployed | Yes (`unemployed_clients`) |
| `'PRIJEM'` | Credit transaction | Yes (`NDI` inflow, excl. loan disb. & `'UROK'`) |
| `'VYDAJ'`, `'VYBER'` | Debit / withdrawal transaction | Yes (`NDI` outflow, excl. `'UVER'`) |
| `'UROK'` | Interest credit | No (excluded from `NDI`) |
| `'UVER'` | Loan installment debit | No (excluded from `NDI`) |

## 3. District Credit Risk Snapshot (`report_month = '2026-10'`)

| `district_id` | `district_name` | `region` | `running_loans` | `loans_in_arrears` | `outstanding_principal_czk` | `avg_account_balance_czk` | `unemployed_clients` | `avg_salary_czk` | `unemployment_rate` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Ceske Budejovice | Jihocesky kraj | 4 | 2 | 273004.0 | 75348.98 | 0 | 10045.0 | 1.7 |
| 4 | Plzen-mesto | Plzensky kraj | 3 | 1 | 318513.0 | 95249.36 | 0 | 10787.0 | 2.1 |
| 5 | Olomouc | Olomoucky kraj | 4 | 1 | 272846.0 | 71728.41 | 0 | 8944.0 | 4.2 |
| 1 | Ostrava-mesto | north Moravia | 12 | 0 | 769779.0 | 84463.60 | 14 | 10673.0 | 6.43 |
| 10 | Liberec | Liberecky kraj | 7 | 0 | 539147.0 | 96928.78 | 0 | 9198.0 | 4.0 |
| 12 | Opava | Moravskoslezsky kraj | 5 | 0 | 300986.0 | 82305.21 | 0 | 8902.0 | 4.7 |
| 7 | Hradec Kralove | Kralovehradecky kraj | 4 | 0 | 284946.0 | 66140.88 | 0 | 9425.0 | 2.5 |
| 11 | Karvina | Moravskoslezsky kraj | 3 | 0 | 234831.0 | 78063.13 | 0 | 10177.0 | 7.7 |
| 3 | Brno-mesto | Jihomoravsky kraj | 2 | 0 | 230628.0 | 95177.93 | 0 | 9897.0 | 1.6 |
| 8 | Pardubice | Pardubicky kraj | 3 | 0 | 180093.0 | 76215.70 | 0 | 9538.0 | 2.8 |
| 2 | Hl.m. Praha | Praha | 2 | 0 | 80254.0 | 74947.84 | 0 | 12541.5 | 0.6 |
| 9 | Zlin | Zlinsky kraj | 2 | 0 | 57538.0 | 45603.32 | 0 | 9624.0 | 2.3 |

## 4. Reporting Caveats

- `district_risk_monthly` (36 rows across 3 months) is a month-end district-grain snapshot; summing across `report_month` values multiplies active loan counts and principal. Always filter to a single `report_month` (e.g., `'2026-10'`).
- All monetary columns (`outstanding_principal_czk`, `avg_account_balance_czk`, `avg_salary_czk`, `ndi_czk`) are denominated in CZK.