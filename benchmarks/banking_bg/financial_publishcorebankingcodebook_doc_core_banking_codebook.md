# Data Governance Core Banking Codebook

Snapshot at `2026-08-02 09:00:00`: `district` (12 rows), `client` (200 rows, `1947-02-22` to `2008-06-10`), `account` (180 rows, `2024-10-11` to `2026-04-02`), `disp` (216 rows), `card` (86 rows), `permanent_order` (270 rows, gross `$429,526.00`, avg `$1,590.84`), `loan` (40 rows, `2025-09-01` to `2026-04-28`, gross `$2,955,173.00`, avg `$73,879.32`), `trans` (480 rows, `2024-10-11` to `2026-08-02 22:55:21`, gross `$3,647,118.65`, avg `$7,598.16`, 20 executed transactions).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Loans in Arrears | Delinquent running contracts (`loan.status = 'D'`). |
| Bad Loans | Non-performing or defaulted loans (`loan.status IN ('B', 'D')`). |
| Statement Fee Posting | Monthly fee rows posted with `trans.type = 'VYBER'`, `trans.operation = 'POPLATEK'`, `trans.k_symbol = 'SLUZBY'`. |

## 2. Bespoke Metrics

- **Net Cash Flow** = Sign `trans.amount` (`amount > 0`) by `trans.type`: `+amount` for `PRIJEM`, `-amount` for `VYDAJ` and `VYBER`.
- **Seasoned Bad Loan Ratio (SBLR)** = `COUNT(loan.status IN ('B', 'D')) / COUNT(*)` from `loan` where `loan.date <= date(reporting_date, '-90 days')`.
- **Net Deposit Inflow (NDI)** = `SUM(trans.amount)` for `trans.type = 'PRIJEM'` where `COALESCE(trans.k_symbol, '') NOT IN ('UVER', 'UROK')` minus `SUM(trans.amount)` for `trans.type IN ('VYDAJ', 'VYBER')` where `COALESCE(trans.k_symbol, '') != 'UVER'`.

## 3. Ledger & Status Encodings

| Column | Stored Value | Meaning | Application / Rule |
| --- | --- | --- | --- |
| `trans.type` | `PRIJEM` / `VYDAJ` / `VYBER` | Credit inflow / Debit transfer / Cash or fee withdrawal | `+amount` for `PRIJEM`; `-amount` for `VYDAJ`, `VYBER` |
| `trans.operation` | `VKLAD` / `PREVOD Z UCTU` / `PREVOD NA UCET` | Cash deposit / Incoming transfer / Outgoing transfer | Standard transfer/deposit |
| `trans.operation` | `VYBER KARTOU` / `VYBER` / `POPLATEK` / `UROK` | Card payment / ATM-teller cash / Fee charge / Credited interest | `UROK` excluded from NDI |
| `trans.k_symbol` | `SIPO` / `POJISTNE` / `LEASING` / `DUCHOD` | Utilities / Insurance / Leasing / State pension credit | Included in NDI |
| `trans.k_symbol` | `SLUZBY` / `UROK` / `SANKC. UROK` / `NULL` | Statement fee / Interest credit / Penalty interest / None | `UROK` excluded from NDI inflows |
| `trans.k_symbol` | `UVER` | Loan disbursement (`PRIJEM`) or instalment (`VYDAJ`) | Excluded from NDI |
| `account.frequency` | `POPLATEK MESICNE` / `POPLATEK TYDNE` / `POPLATEK PO OBRATU` | Monthly / Weekly / Per-transaction statement | 30 CZK/mo; 15 CZK/wk (60/mo); 2 CZK/trans |
| `loan.status` | `A` / `B` / `C` / `D` | Paid off / Defaulted / Current / In arrears | `B`, `D` count as Bad Loans in SBLR |
| `client.employment_code` | `Z` / `N` / `R` | Employed (zamestnany) / Unemployed (nezamestnany) / Retired (duchodce) | Client segmentation |

## 4. Reporting Caveats

- Database catalog descriptions are intentionally unpopulated; use this codebook exclusively.
- All `trans.amount` values are unsigned (`> 0`); always apply the `trans.type` sign rule.
- `trans.k_symbol` is `NULL` on regular deposits/withdrawals; wrap filters in `COALESCE(k_symbol, '')` so `NULL` rows are not dropped.