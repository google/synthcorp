# Monthly Executive Credit Risk Assessment — 2026-08

Period ending `2026-08-30 18:00:00` (simulation timestamp `2026-08-30 17:00:00`). Covers 12 `district` rows, 200 `client` rows, 180 `account` rows, 46 `loan` rows (3,476,036.00 CZK gross), and 5,486 `trans` rows.

## 1. Terminology & Status Encodings

| Stored value / Term | Meaning | Analytical rule |
| --- | --- | --- |
| `B`, `D` | Bad loan statuses (`loan.status`) | Count toward `bad_loans_bd` and `loans_in_arrears` |
| `N` | Unemployed client (`client.employment_code`) | Counts toward `unemployed_clients` |
| `PRIJEM` | Credit transaction (`trans.type`) | Included in NDI unless loan disbursement or `UROK` |
| `VYDAJ`, `VYBER` | Debit transaction (`trans.type`) | Subtracted in NDI unless `UVER` |
| `UROK` | Interest credit (`trans.k_symbol`) | Excluded from NDI inflows |
| `UVER` | Loan installment debit (`trans.k_symbol`) | Excluded from NDI outflows |

## 2. Executive KPIs & Metric Formulas (2026-08)

- **Seasoned Bad Loan Ratio (`sblr`)** = `bad_loans_bd` (loans in `status IN ('B', 'D')`) ÷ `seasoned_loans_90d` (loans originated ≥ 90 days before reporting date). For `2026-08`: `1 ÷ 40 = 0.025` (2.5%).
- **Net Deposit Inflow (`ndi_czk`)** = `SUM(trans.amount)` for `type = 'PRIJEM'` (excluding loan disbursements and `k_symbol = 'UROK'`) minus `SUM(trans.amount)` for `type IN ('VYDAJ', 'VYBER')` (excluding `k_symbol = 'UVER'`). For `2026-08`: `0.0` CZK.

## 3. District Credit Risk Snapshot (`2026-08`)

All `unemployed_clients` (`employment_code = 'N'`) counts across all 12 districts equal `0` for `report_month = '2026-08'`.

| `district_id` | `district_name` | `region` | `running_loans` | `loans_in_arrears` | `outstanding_principal_czk` | `avg_account_balance_czk` | `avg_salary_czk` | `unemployment_rate` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Ostrava-mesto | north Moravia | 10 | 0 | 677879.0 | 40325.62 | 10673.0 | 6.43 |
| 2 | Hl.m. Praha | Praha | 2 | 0 | 91224.0 | 39067.61 | 12541.5 | 0.6 |
| 3 | Brno-mesto | Jihomoravsky kraj | 1 | 0 | 92300.0 | 31940.03 | 9897.0 | 1.6 |
| 4 | Plzen-mesto | Plzensky kraj | 2 | 0 | 231486.0 | 48514.34 | 10787.0 | 2.1 |
| 5 | Olomouc | Olomoucky kraj | 2 | 0 | 236965.0 | 43006.81 | 8944.0 | 4.2 |
| 6 | Ceske Budejovice | Jihocesky kraj | 4 | 1 | 249172.0 | 48309.13 | 10045.0 | 1.7 |
| 7 | Hradec Kralove | Kralovehradecky kraj | 4 | 0 | 308052.0 | 37993.83 | 9425.0 | 2.5 |
| 8 | Pardubice | Pardubicky kraj | 2 | 0 | 159650.0 | 36177.73 | 9538.0 | 2.8 |
| 9 | Zlin | Zlinsky kraj | 2 | 0 | 64524.0 | 28046.08 | 9624.0 | 2.3 |
| 10 | Liberec | Liberecky kraj | 3 | 0 | 165204.0 | 37800.32 | 9198.0 | 4.0 |
| 11 | Karvina | Moravskoslezsky kraj | 2 | 0 | 149002.0 | 30535.43 | 10177.0 | 7.7 |
| 12 | Opava | Moravskoslezsky kraj | 5 | 0 | 322072.0 | 43126.57 | 8902.0 | 4.7 |

## 4. Reporting Caveats

- `district_risk_monthly` is a month-end district-grain snapshot; summing across `report_month` values multiplies active loan counts (`running_loans`, `loans_in_arrears`) and `outstanding_principal_czk`. Always filter to a single `report_month` (`'2026-08'`).
- All monetary columns (`outstanding_principal_czk`, `avg_account_balance_czk`, `avg_salary_czk`, `ndi_czk`) are denominated in CZK.