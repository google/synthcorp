# Tom Labor Productivity & Staffing Optimization Model

Operational labor analytics reference for the `sbx_tom` modeling family across 26 store locations as of 2026-08-17 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Assignment | Scheduled work block in `shift_assignments` (1,044 rows, window 2026-08-01 to 2026-08-17). |
| Time Punch | Actual clock-in/out event in `time_punches` (1,044 rows) mapping to `break_records` (1,044 rows). |
| Staged Labor Clock | Timecard punch records ingested in `stg_sched_time_clock` (558 rows) from scheduling systems. |
| Production Sandbox | Feature and scoring tables `sbx_tom_labor_model`, `sbx_tom_labor_model_features`, `sbx_tom_labor_model_scores` (0 rows populated). |

## 2. Bespoke Metric Formulas & Thresholds

- **Aggregated Store Labor Cost**: SUM(`int_labor_cost.gross_revenue`) across 72 rows totaling $79,736.75 (average $1,107.45 per store-day).
- **Scheduled Labor Hours**: SUM(`int_labor_hours.gross_revenue`) totaling 3,977.00 hours across 64 records (average 62.14 hours/record).
- **Productivity Output Index**: Ratio calculated in `rpt_labor_productivity_weekly` ($8,064.00 gross metric across 72 records, baseline $112.00/unit).
- **Overtime Breach Limit**: Identified via `rpt_overtime_weekly` tracking across 72 weekly records spanning punch range 1 to 558.
- **Tip Pool Rate**: SUM(`tip_pools.gross_revenue`) of $20,606.35 divided by 128 allocations (mean $160.99 per store pool).

## 3. Labor Reporting Tables & Coverage

| Table Name | Stored Volume | Ground-Truth Scope | Counts in Labor Model |
| --- | --- | --- | --- |
| `int_labor_hours` | 64 rows | 2026-08-08 to 2026-08-16 | Yes |
| `int_labor_cost` | 72 rows | 2026-08-08 to 2026-08-16 | Yes |
| `agg_labor_store_day` | 72 rows | 2026-08-08 to 2026-08-16 | Yes |
| `daily_labor_summary` | 16 rows | 2026-08-01 to 2026-08-16 | Yes |
| `labor_daily_summary_by_store` | 16 rows | 2026-08-07 to 2026-08-14 | Yes |
| `sched_shifts` | 975 rows | System scheduling raw table | No (Staging uses 558) |
| `labor_forecasts` | 0 rows | Unpopulated pipeline table | No |
| `labor_targets` | 0 rows | Unpopulated pipeline table | No |

## 4. Reporting Caveats

- Sandbox model tables (`sbx_tom_labor_model`, `_features`, `_scores`) are currently at 0 rows; queries must execute directly against `int_labor_hours` and `int_labor_cost`.
- Store coverage is limited: while `dim_store` has 27 rows (26 stores), `int_labor_hours` covers only 64 store-days.
- Shift template windows strictly span 05:30 to 13:00; overnight shifts do not exist in `shift_templates` (9 rows).
- Time punches in historical partition `fct_time_punches_2026_05` through `_2026_07` contain 477 rows per month, whereas August contains 558 rows in `fct_time_punches`.