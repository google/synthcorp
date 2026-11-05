# Labor and Scheduling Report — Week Ending 2026-08-07

Reporting window `2026-08-01` to `2026-08-07` (as of `2026-08-07 16:00:00`): 14 `employees` across 6 `job_roles`, 54 `shift_assignments`, 54 `time_punches`, and $19,636.40 in `net_sales` across 1,523 `receipt_count` (out of 1,596 total `receipts` rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Scheduled Shift | One `shift_assignments` row (54 total) generated from 6 `shift_templates` (earliest start `05:30`, latest `06:00`). |
| Time Punch | One `time_punches` row (54 total) recording actual attendance; paired 1:1 with `shift_assignments`. |
| Break Record | One `break_records` row (63 total) logged during active `time_punches`. |
| Daily Labor Rollup | One `daily_labor_summary` row (7 rows, `2026-08-01` to `2026-08-07`) aggregating `scheduled_hours`, `worked_hours`, and `labor_cost`. |
| Tip Pool | Daily tip pool (`tip_pools`: 7 rows, $2,750.13 total) distributed via `tip_allocations` (30 rows, average $91.67). |

## 2. Metrics & Formulas

- **Hours Variance** = `SUM(worked_hours) - SUM(scheduled_hours)` read from `daily_labor_summary` across the 7 reporting days.
- **Labor Cost Percentage** = `SUM(daily_labor_summary.labor_cost) / weekly_store_sales_summary.net_sales` (where `net_sales` = $19,636.40 and `tax_collected` = $1,669.74).
- **Sales per Worked Hour** = `$19,636.40 / SUM(daily_labor_summary.worked_hours)`.
- **Tip Allocation Integrity** = `SUM(tip_allocations)` ($2,750.13 across 30 rows) must equal `SUM(tip_pools)` ($2,750.13 across 7 rows, averaging $392.88/day).

## 3. Labor & Payroll Table States

| Table | Stored Rows | Window / Value | Counts in Weekly Labor Cost |
| --- | --- | --- | --- |
| `shift_assignments` | 54 | `2026-08-01` .. `2026-08-07` | No (scheduled baseline only) |
| `time_punches` | 54 | `2026-08-01` .. `2026-08-07` | Yes (drives `worked_hours` and `labor_cost`) |
| `break_records` | 63 | `2026-08-01` .. `2026-08-07` | Deducted if unpaid |
| `time_off_requests` | 2 | `2026-08-06` .. `2026-08-07` | No |
| `training_completions` | 10 | `2026-08-07` (5 `training_courses`) | Included if logged in `time_punches` |
| `tip_allocations` | 30 | $2,750.13 total | No (pass-through liability) |

## 4. Reporting Caveats

- **Payroll unexecuted**: `pay_periods` has 1 row (`2026-08-14`), while `payroll_runs`, `payroll_lines`, and `payroll_deductions` have 0 rows; query `daily_labor_summary` for `labor_cost`, never payroll tables.
- **Receipt denominator**: Labor productivity uses `receipt_count` = 1,523 ($19,636.40 `net_sales`), excluding 29 `receipt_voids` and unclosed tickets from the 1,596 total `receipts` ($19,975.39 gross).
- **Roster alignment**: All 14 `employees` (hired `2026-07-25`) have exactly 1 row in `employee_job_roles` (14 rows), preventing multi-role rate ambiguity.
- **Operational cross-checks**: During this window, staff logged 2 `water_filter_changes` (`filters_changed` = 2 on `2026-08-07`), 14 `grinder_calibrations`, 14 `sanitation_checks`, and 6 `survey_responses` (`survey_responses_received` = 6).