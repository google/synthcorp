# Head Office Labor and Scheduling Report - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Scheduled Shift | Planned store assignment recorded in `shift_assignments` (1,295 rows) or `sched_shifts` (1,233 rows). |
| Punched Hours | Actual worked duration captured via `time_punches` (1,295 rows) and staging `stg_sched_time_clock` (816 rows). |
| Labor Productivity | Weekly output ratio tracked in `rpt_labor_productivity_weekly` (104 rows, $14,208.00 gross metric). |
| Overtime Control | Weekly exception tracking for hours exceeding scheduled thresholds, logged in `rpt_overtime_weekly` (104 rows). |

## 2. Metric Formulas and Thresholds

- **Weekly Labor Productivity** = SUM(`amount`) / SUM(`labor_hours`) reading `rpt_labor_productivity_weekly` ($14,208.00 total across 104 rows; $136.62 weekly store average).
- **Scheduled vs Punched Variance** = SUM(`clock_out` - `clock_in`) - SUM(`shift_end` - `shift_start`), evaluated across 1,295 `time_punches` and 1,295 `shift_assignments`.
- **Integrated Labor Cost** = SUM(`labor_cost_amount`) from `int_labor_cost` (104 rows totaling $116,093.75; $1,116.29 average per record).
- **Overtime Record Volume** = COUNT(`overtime_instance_id`) from `rpt_overtime_weekly` across 104 store-week entries spanning IDs 1 through 104.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Productivity |
| --- | --- | --- |
| `ACTIVE` | Active rostered employee (`dim_status_code`, 112 active staff in `employees`). | Yes |
| `WORKED` | Completed shift with matched punch pairs in `fct_time_punches` (816 records). | Yes |
| `TIME_OFF` | Approved or pending absence request in `time_off_requests` (11 rows). | No |
| `UNPAID` | Non-compensable break intervals captured in `break_records` (1,295 rows). | No |

## 4. Reporting Caveats

- Ingestion lag: `int_labor_hours` covers 88 records through 2026-08-19; punches for 2026-08-20 through 2026-08-21 17:00:00 remain unaggregated.
- Payroll execution: Current active pay period runs 2026-08-17 to 2026-08-31 (`pay_periods`: 2 rows), with 0 posted rows in `payroll_runs` and `fct_payroll_lines`.
- Coverage scope: Scheduling metrics cover 112 employees across 26 stores operating within the `America/Los_Angeles` timezone.
- Core schedule discrepancy: `sched_shifts` contains 1,233 records while normalized staging `stg_sched_shifts` contains 816 records.