# Head Office Labor and Scheduling Report - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Punched Hours | Work duration recorded in `time_punches` (1,682 rows) or warehouse `fct_time_punches` (1,217 rows). |
| Scheduled Shift | Assigned shift duration defined in `shift_assignments` (1,682 rows) or `sched_shifts` (1,634 rows). |
| Break Record | Mandatory meal or rest periods captured in `break_records` and `sched_breaks` (1,682 and 1,634 rows). |
| Tip Allocation | Aggregated pool amount from `tip_pools` (224 records, $39,041.03 gross amount). |

## 2. Bespoke Metrics and Thresholds

- **Labor Productivity** = `revenue` ÷ SUM(`labor_hours`) computed in `rpt_labor_productivity_weekly` (160 rows, aggregate total $24,960.00, average $156.00). Alert threshold: < $120.00/hr.
- **Scheduled vs Punched Variance** = SUM(`time_punches.duration`) − SUM(`shift_assignments.duration`); aggregated in `int_labor_hours` (144 rows, baseline $8,756.50).
- **Overtime Exposure** = Count and duration of hours exceeding 40 hours/week logged in `rpt_overtime_weekly` (160 rows across stores).
- **Store Labor Cost** = Total spend from `int_labor_cost` (160 rows, $172,498.75 gross amount, average $1,078.12 per store-day).

## 3. Status Encodings

| Stored value | Meaning | Counts toward labor |
| --- | --- | --- |
| `PUNCHED` | Physical clock-in/out captured in `sched_time_clock` (1,634 rows) | Yes |
| `SCHEDULED` | Roster assignment in `sched_shifts` without completed punch | No |
| `APPROVED` | Granted absence in `time_off_requests` (13 rows, 2026-08-01 to 2026-08-26) | No |
| `PROCESSED` | Compensated run line in `payroll_lines` (112 rows for 112 active `employees`) | Yes |

## 4. Reporting Caveats

- Warehouse staging in `stg_sched_shifts` and `fct_time_punches` covers 1,217 rows strictly between 2026-08-08 05:30 and 2026-08-27 13:00; earlier August punches remain in core OLTP tables.
- All 9 records in `shift_templates` enforce start bands between 05:30 and 13:00; overnight labor is absent from scheduled shifts.
- Single executed payroll run (`payroll_runs` = 1, dated 2026-08-28) reconciles $125,742.75 gross amount and $22,633.60 across 112 deductions (`payroll_deductions`).
- `sched_locations` contains 20 scheduling units, whereas `dim_store` reflects 27 stores; 7 locations do not report automated schedule clock events.