# Head Office Labor and Scheduling Report - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Punched Shift | Actual clock session in `time_punches` (417 rows) matched 1:1 with `break_records` (417 rows). |
| Scheduled Shift | Shift planned in core `shift_assignments` (417 rows) or vendor `sched_shifts` (360 rows). |
| Time Off Request | Absence filing in `time_off_requests` (4 rows) across the window 2026-08-01 to 2026-08-07. |
| Store Footprint | 20 total store locations operating in timezone `America/Los_Angeles`. |

## Labor Metrics

- **Scheduled vs Punched Variance** = SUM(`time_punches.duration_hours`) - SUM(`shift_assignments.scheduled_hours`); store alert triggers at ±5.0 hours variance.
- **Overtime Hours** = SUM(GREATEST(0, `time_punches.duration_hours` - 40.0)) across active headcount in `employees` (112 rows); threshold ceiling is 0.0 OT hours.
- **Labor Cost Ratio** = SUM(`daily_labor_summary.labor_cost`) ÷ SUM(`daily_sales_summary.net_sales`); maximum target threshold is 22.0%.
- **Sales Per Labor Hour** = SUM(`receipts.total_amount`) ÷ SUM(`time_punches.duration_hours`); productivity target is ≥ $85.00/hr against the $48,729.75 receipt gross (5,320 receipts).

## Status Encodings

| Stored value | Meaning | Counts toward labor hours |
| --- | --- | --- |
| `1` | Bereavement / civic leave in `pplhr_time_off_activities` | No |
| `2` | Accrued paid time off in `pplhr_time_off_activities` | No |
| `3` | Unpaid leave in `pplhr_time_off_activities` | No |
| `05:30` | Earliest opening shift boundary across 9 `shift_templates` | Yes |
| `13:00` | Latest closing shift boundary across 9 `shift_templates` | Yes |

## Reporting Caveats

- Internal labor tables record 417 `shift_assignments` and 417 `time_punches`, whereas external integration tables hold only 360 `sched_shifts` and 360 `sched_time_clock` rows.
- Store summary table `labor_daily_summary_by_store` contains only 8 store records for 2026-08-07, despite 20 total locations in `stores`.
- Punches and assignments span 2026-08-01 through 2026-08-07, whereas official payroll in `pay_periods` covers 2026-08-17 through 2026-08-31.
- Tip distributions in `tip_pools` (56 records, $8,536.17 gross) exist only at pool aggregate level; `tip_allocations` contains 0 rows.