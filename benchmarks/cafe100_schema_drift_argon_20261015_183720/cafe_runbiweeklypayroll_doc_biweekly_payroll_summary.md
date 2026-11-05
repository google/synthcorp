# Biweekly Payroll Run Summary Report (`payroll_run_id = 1`)

Execution Date: `2026-08-14` | Pay Period: `2026-08-01` to `2026-08-14` | Active Employees: 14 across 6 `job_roles`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `payroll_runs` | Master execution record (`payroll_run_id = 1`) for `pay_periods` ending `2026-08-14`. |
| `payroll_lines` | Individual employee pay summaries (14 rows, 1 per employee in `employees`). |
| `time_punches` | Shift clock-in/out records (108 rows matching 108 `shift_assignments`) totaling 921.24 hours. |
| `tip_allocations` | Employee tip distributions (55 rows, $5,263.27 total) sourced from 14 daily `tip_pools`. |
| `payroll_deductions` | Statutory tax withholding records (14 rows, $3,440.83 total, $245.77 average). |

## 2. Metrics & Formulas

- **Total Gross Wages (`total_gross`)** = $19,115.71, calculated from 921.24 `total_hours_worked` across 108 `time_punches` and role rates in `employee_job_roles` (14 rows).
- **Tax Withholding (`total_deductions`)** = `ROUND(total_gross * 0.18, 2)` = $3,440.83. Applied strictly at a flat 18% deduction rate against `total_gross` (tips are excluded from the withholding base).
- **Total Allocated Tips (`total_tips`)** = SUM(`tip_allocations`) = $5,263.27 ($95.70 average across 55 rows).
- **Net Pay Disbursement (`total_net`)** = `total_gross` ($19,115.71) + `total_tips` ($5,263.27) − `total_deductions` ($3,440.83) = $20,938.15.

## 3. General Ledger & Settlement Summary

| Table | Volume | Total Amount | Operational Window |
| --- | --- | --- | --- |
| `payroll_runs` | 1 row | $19,115.71 (Gross) | `2026-08-14` to `2026-08-14` |
| `tip_pools` | 14 rows | $5,263.26 | `2026-08-01` to `2026-08-14` |
| `tip_allocations` | 55 rows | $5,263.27 | `2026-08-01` to `2026-08-14` |
| `payroll_deductions` | 14 rows | $3,440.83 | `2026-08-14` to `2026-08-14` |
| `journal_lines` | 204 rows | $115,828.47 | `2026-08-01` to `2026-08-14` (102 `journal_entries`) |
| `bank_transactions` | 16 rows | $48,530.68 | `2026-08-02` to `2026-08-15` (1 `bank_accounts` row) |

## 4. Reporting Caveats

- **Tip pool rounding variance**: The 14 `tip_pools` rows sum to $5,263.26 ($375.95 average), whereas the 55 `tip_allocations` rows sum to $5,263.27. Payroll net pay uses `tip_allocations` ($5,263.27).
- **Bank settlement lag**: While `payroll_runs` and `journal_entries` close on `2026-08-14`, `bank_transactions` extend through `2026-08-15` to capture clearing of the $20,938.15 net disbursement.
- **Unpaid breaks**: 130 `break_records` and 4 `time_off_requests` (`2026-08-06` to `2026-08-09`) are already netted out of the 921.24 `total_hours_worked`.