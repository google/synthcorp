# Regional Workforce Adaptation Report — Ostrava-mesto

Simulation timestamp `2026-11-03 09:00:00` (Day 95). Covers `district_id = 1` (`district_name = 'Ostrava-mesto'`) within the 12-district, 200-client, 180-account, 60-loan, and 17,158-transaction (`trans`) perimeter.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Day 95 Retraining | Municipal programme in `Ostrava-mesto` transitioning ~50% of displaced workers from `employment_code = 'N'` back to `'Z'`. |
| Salary Run | Monthly batch posting `PRIJEM` credits in `trans`, funding subsequent `UVER` loan installment debits. |
| Loan Cure | Settlement of missed `UVER` installments from resumed payroll, reverting `loan` status from `'D'` to `'C'`. |

## 2. Metrics & Ostrava-mesto State (`district_id = 1`)

- **District Unemployment Rate** = `13.21` (`unemployment_rate` post-Day 95 retraining).
- **Workforce Distribution** = `28` `employed_clients` (`employment_code = 'Z'`), `7` `unemployed_clients` (`employment_code = 'N'`), and `18` `retired_clients` (53 total tracked clients in `district_id = 1`).
- **Active District Loan Book** = `9` `current_running_loans` (`'C'`) + `3` `loans_in_arrears` (`'D'`).
- **Global Portfolio Benchmarks** = `loan`: 60 rows (`$4,576,753.00` gross, `$76,279.22` average); `permanent_order`: 270 rows (`$429,526.00` gross, `$1,590.84` average); `trans`: 17,158 rows (`$37,582,514.25` gross, `$2,190.38` average).

## 3. Code & Status Encodings

| Stored value | Table / Column | Meaning | Counts as Active / Performing |
| --- | --- | --- | --- |
| `'Z'` | `client` (`employment_code`) | Employed client (28 in `Ostrava-mesto`). | Yes |
| `'N'` | `client` (`employment_code`) | Unemployed / displaced client (7 in `Ostrava-mesto`). | No |
| `'C'` | `loan` (`status`) | Current running loan (9 in `Ostrava-mesto`). | Yes |
| `'D'` | `loan` (`status`) | Running loan in arrears (3 in `Ostrava-mesto`). | No (until cured) |
| `'PRIJEM'` | `trans` | Credit transaction (includes regular monthly payroll credits). | Yes |
| `'UVER'` | `trans` / `permanent_order` | Loan installment payment. | Yes |

## 4. Reporting Caveats

- Re-employed borrowers (`'N'` to `'Z'` on Day 95) remain in loan status `'D'` until the next monthly salary run posts `PRIJEM` credits and clears missed `UVER` installments.
- `trans` records span `2024-10-11` to `2026-11-03 22:48:08`, exceeding the simulation snapshot timestamp (`2026-11-03 09:00:00`) by 13 hours 48 minutes.
- Historical monthly risk snapshots are stored in `district_risk_monthly` (36 rows) and dated views (`2026_08_30`, `2026_09_29`, `2026_10_29`, 12 rows each).