# Bean Barn Payroll Integration Reference Memo

Final PayNorth integration and alignment with Roast & Ritual biweekly payroll cycles as of 2026-08-28.

## 1. Terminology

| Term | Definition |
| --- | --- |
| PayNorth Run | Source legacy payroll batch executed via `bbpay_pay_run` (4 historical runs, $120,637.00 total gross). |
| Unified Pay Run | Target biweekly execution in `payroll_runs` covering 112 active employees across both brands. |
| Tip Pool | Shift-based daily gratuity accrued in `tip_pools` (224 records, $39,041.03 total), distributed pre-tax. |
| Integration Deduction | Standard benefit/withholding entry stored in `payroll_deductions` (112 records, $22,633.60 total). |

## 2. Metrics & Formulas

- **Consolidated Gross Payroll**: SUM(`gross_pay`) across `payroll_runs` = $125,742.75 for run date 2026-08-28.
- **PayNorth Historical Average Run**: SUM(`gross_amount`) / COUNT(`pay_run_id`) in `bbpay_pay_run` = $30,159.25 across 4 runs.
- **Effective Deduction Rate**: SUM(`amount`) in `payroll_deductions` ($22,633.60) ÷ consolidated gross ($125,742.75) = 18.00%.
- **Average Daily Tip Yield**: SUM(`total_amount`) in `tip_pools` ($39,041.03) ÷ 224 pool records = $174.29 per store-day pool.

## 3. Status & Pay Component Encodings

| Stored Code | Meaning / Entity | Total Rows | Counts Toward Net Pay |
| --- | --- | --- | --- |
| `bbpay_pay_run` | Legacy PayNorth pay execution | 4 | No (Historical reference) |
| `payroll_runs` | Roast & Ritual integrated run (2026-08-28) | 1 | Yes (Current GL post) |
| `payroll_lines` | Employee-level pay distribution records | 112 | Yes |
| `payroll_deductions`| Statutory and benefit deductions | 112 | Yes (Negative offset) |
| `tip_pools` | Collected POS tip receipts across shifts | 224 | Yes (Allocated to pay) |

## 4. Reporting Caveats

- `fct_payroll_lines` currently contains 0 rows in the data warehouse; analyst queries must join operational tables `payroll_runs` and `payroll_deductions` directly.
- The 6 legacy Bean Barn stores (`bb_tbl_store`) map into the unified 26-store estate (`stores`), covering 60 PayNorth employees (`bbpay_employee`) now consolidated into the 112 company employees (`employees`).
- GL reconciliation matches via journal entries: payroll labor expenses must clear through `journal_entries` against QBO entries (`qbo_journal_entry` count: 224).
- `tip_allocations` table has 0 rows; actual gratuity allocations must be calculated directly from `tip_pools` against shift hours in `time_punches` (1,682 punches).