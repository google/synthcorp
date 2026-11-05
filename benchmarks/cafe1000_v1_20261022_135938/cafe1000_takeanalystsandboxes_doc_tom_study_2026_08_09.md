# Tom Labor Productivity & Staffing Optimization Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Labor Hours | Worked employee duration aggregated in `int_labor_hours` and `agg_labor_store_day`. |
| Shift Template | Predefined scheduling block from `shift_templates` spanning 05:30 to 13:00. |
| Labor Cost | Fully loaded store labor wages tracked in `int_labor_cost`. |
| Overtime Record | Weekly overtime instances tracked by store in `rpt_overtime_weekly`. |

## 2. Metric Formulas and Thresholds

- **Labor Productivity Rate** = SUM store sales ÷ SUM(`int_labor_hours.hours`); weekly store benchmark logs at $24.00/hour ($192.00 total across 8 stores in `rpt_labor_productivity_weekly`).
- **Store Labor Spend** = SUM(`int_labor_cost.amount`); recorded at $8,412.00 across 8 stores on 2026-08-08 (mean: $1,051.50 per store).
- **Daily Labor Volume** = SUM(`agg_labor_store_day.gross_hours`); totaled 487.50 hours across 8 stores on 2026-08-08 (mean: 60.94 hours per store).
- **Overtime Tracking** = Monitored store-by-store in `rpt_overtime_weekly` across records 1 through 8.

## 3. Labor Scheduling & Job Role Encodings

| Stored Category | Count | Status / Meaning | Counts in Productivity |
| --- | --- | --- | --- |
| `job_roles` | 6 rows | Configured corporate job classifications | Yes |
| `shift_templates` | 9 rows | Active baseline shift templates (05:30 to 13:00) | Yes |
| `sched_shifts` | 477 rows | Assigned schedule shifts across 112 employees | Yes |
| `sbx_tom_labor_model` | 0 rows | Tom labor optimization model outputs | Pending population |

## 4. Reporting Caveats

- `sbx_tom_labor_model`, `sbx_tom_labor_model_features`, and `sbx_tom_labor_model_scores` contain 0 rows as of 2026-08-09 14:00:00; training features must source directly from `int_labor_hours` and `int_labor_cost`.
- `rpt_labor_productivity_weekly`, `rpt_labor_vs_sales_daily`, and `agg_labor_store_day` only report for 8 stores on 2026-08-08, despite 20 locations active in `stores`.
- Historical scheduled shifts total 477 in `sched_shifts`, but partition `stg_sched_shifts` and `fct_time_punches` only cover 60 entries for 2026-08-08.
- Configured `shift_templates` only span morning to mid-day start windows (05:30 to 13:00); evening coverage operates outside standard templates.