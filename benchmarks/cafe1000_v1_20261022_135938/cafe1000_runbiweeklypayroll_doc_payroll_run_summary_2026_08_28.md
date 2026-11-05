# Roast & Ritual Holdings — Bi-Weekly Payroll Run Reference

Bi-weekly payroll execution for period ending 2026-08-28 16:00:00 covering 112 employees across 8 company-owned stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `payroll_runs` | Master payroll execution record; 1 batch row on 2026-08-28 totaling $125,742.75. |
| `payroll_lines` | Individual employee earnings records; 112 rows covering 112 active employees. |
| `payroll_deductions` | Tax and benefit withholding entries; 112 rows totaling $22,633.60. |
| `tip_pools` | Collected shift tip pools; 224 records from 2026-08-01 through 2026-08-28 totaling $39,041.03. |

## 2. Metrics

- **Gross Pay Total** = SUM(`gross_pay`) in `payroll_runs` / `payroll_lines`; evaluates to $125,742.75 for the 2026-08-28 run.
- **Total Deductions** = SUM(`amount`) in `payroll_deductions`; evaluates to $22,633.60 across 112 employee line items (average $202.09).
- **Tip Pool Collected** = SUM(`amount`) in `tip_pools`; evaluates to $39,041.03 across 224 records (average $174.29).
- **Net Disbursements** = SUM(`payroll_runs.gross_amount`) − SUM(`payroll_deductions.amount`); evaluates to $103,109.15.

## 3. Reporting Caveats

- `tip_allocations` contains 0 rows; tip pool collections ($39,041.03 in `tip_pools`) have not been disaggregated to employee payroll lines.
- `fct_payroll_lines` contains 0 rows in the reporting mart; analytical queries must join directly against operational `payroll_lines` (112 rows).
- `benefit_enrollments` contains 0 rows; benefit deductions are aggregated directly into `payroll_deductions` without policy-level linkage.
- The 112 payees span all 8 company-owned store locations; franchise units run outside company payroll under separate franchise agreements.