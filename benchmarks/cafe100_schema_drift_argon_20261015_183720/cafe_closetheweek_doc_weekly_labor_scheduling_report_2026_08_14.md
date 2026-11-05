# Labor and Scheduling Report — Week Ending 2026-08-14

Reporting window `2026-08-08` to `2026-08-14` (as of `2026-08-14 16:00:00`): 1,483 `receipt_count`, $19,296.22 `net_sales`, $1,640.58 `tax_collected`. Across the 14-day operational span (`2026-08-01` to `2026-08-14`), the store employs 14 `employees` across 6 `job_roles` with 108 `shift_assignments` and 108 `time_punches`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Scheduled Shift | A row in `shift_assignments` (108 rows total) generated from `shift_templates` (6 templates, earliest start `05:30`, latest `06:00`). |
| Time Punch | A clock-in/out pair in `time_punches` (108 rows) linked 1:1 with `shift_assignments`, paired with 130 `break_records`. |
| Daily Labor Rollup | One row per business day in `daily_labor_summary` (14 rows covering `2026-08-01` to `2026-08-14`). |
| Tip Pool | Daily gratuity pool in `tip_pools` (14 rows, $5,263.26 total, $375.95 average) distributed via `tip_allocations` (55 rows, $5,263.27 total, $95.70 average). |

## 2. Metrics & Formulas

- **Hours Variance** = `SUM(worked_hours) - SUM(scheduled_hours)` read from `daily_labor_summary`.
- **Labor Cost Percentage** = `SUM(daily_labor_summary.labor_cost) / net_sales`. For `2026-08-08` through `2026-08-14`, the denominator is $19,296.22 (`receipt_count` = 1,483).
- **Sales per Worked Hour** = `net_sales / SUM(daily_labor_summary.worked_hours)`.
- **Punch-to-Shift Adherence** = `COUNT(time_punches) / COUNT(shift_assignments)` (108 / 108 = 1.00 across `2026-08-01` to `2026-08-14`).

## 3. Labor & Payroll Table States

| Table / Entity | Stored Row Count | Window / Value | Counts in `labor_cost` |
| --- | --- | --- | --- |
| `employees` / `employee_job_roles` | 14 rows each | Hired `2026-07-25` | Yes (base rate source) |
| `shift_assignments` / `time_punches` | 108 rows each | `2026-08-01` to `2026-08-14` | Yes (`worked_hours` basis) |
| `break_records` | 130 rows | `2026-08-01` to `2026-08-14` | Deducted if unpaid |
| `time_off_requests` | 4 rows | `2026-08-06` to `2026-08-09` | No |
| `training_completions` | 10 rows | `2026-08-07` (5 `training_courses`) | Yes |
| `payroll_runs` / `payroll_lines` / `payroll_deductions` | 0 rows | 1 `pay_periods` (`2026-08-14`) | No (unposted) |

## 4. Reporting Caveats

- **Unposted Payroll**: `pay_periods` has 1 row (`2026-08-14`), but `payroll_runs`, `payroll_lines`, and `payroll_deductions` contain 0 rows. Always query `daily_labor_summary` and `time_punches` for `labor_cost` and `worked_hours`.
- **Tip Rounding Delta**: `tip_allocations` ($5,263.27 across 55 rows) exceeds `tip_pools` ($5,263.26 across 14 rows) by $0.01 due to split rounding; tips are excluded from `labor_cost`.
- **Weekly Summary Lag**: `weekly_store_sales_summary` has 2 rows ending `2026-08-08`; use `view_weekly_close_overview_2026_08_14` or `daily_sales_summary` (28 rows) for week ending `2026-08-14`.
- **Concurrent Operational Load**: Week ending `2026-08-14` logged `total_variance_cost` of -$22,220.24, 14 `ap_invoices_paid`, 2 `filters_changed`, and 6 `survey_responses_received`.