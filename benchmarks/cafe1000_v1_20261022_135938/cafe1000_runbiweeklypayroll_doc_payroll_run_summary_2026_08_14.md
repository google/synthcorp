# Payroll Run Reference: Pay Period Ending 2026-08-14

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company Store | Corporate-operated retail location; exactly 8 of 20 total `stores` (`pos_s01` through `pos_s08`). |
| Active Headcount | Corporate staff eligible for payroll; 112 rows in `employees` and `pplhr_employees`. |
| Tip Pool | Gratuity collections recorded in `tip_pools`; 112 records totaling $17,878.80. |
| Time Punch | Shift attendance logged via `time_punches` (852 rows) and `sched_time_clock` (791 rows). |

## 2. Metric Formulas

- **Gross Labor Cost** = SUM(`int_labor_cost.gross_amount`); evaluates to $53,501.00 across 48 store-day rows (operational window 2026-08-08 to 2026-08-13).
- **Tip Pool Allocation Base** = SUM(`tip_pools.amount`); evaluates to $17,878.80 (average $159.63 per record across 112 rows, 2026-08-01 to 2026-08-14).
- **Productive Labor Hours** = SUM(`int_labor_hours.gross_amount`); evaluates to 2,481.50 hours across 40 rows.
- **Unadjusted Disbursement Base** = Gross Labor Cost + Tip Pool Allocation Base; totals $71,379.80 before statutory deductions and withholdings.

## 3. Reporting Caveats

- Downstream payroll disbursement tables (`payroll_runs`, `payroll_lines`, `payroll_deductions`, `pplhr_payrolls`, and `fct_payroll_lines`) contain 0 rows as of 2026-08-14 16:00:00.
- Employee-level distributions (`tip_allocations`) and deductions (`benefit_enrollments`) contain 0 rows, preventing automated net pay calculation despite 4 active `benefit_plans`.
- `pay_periods` records 2 future intervals starting 2026-08-17 through 2026-08-31; reporting for the period ending 2026-08-14 relies directly on operational source tables (`int_labor_cost`, `tip_pools`, `time_punches`).
- Attendance punch capture shows system variance: POS labor registers 852 rows in `time_punches` and `break_records`, whereas scheduling registers 791 rows in `sched_time_clock` and `sched_breaks`.