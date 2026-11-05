# Tom Labor Productivity and Staffing Optimization Reference

## Terminology

| Term | Definition |
| --- | --- |
| Scheduled Shift | Planned staff deployment from `sched_shifts` (726 rows; 309 staged in `stg_sched_shifts`). |
| Time Punch | Realized attendance timestamp from `time_punches` (791 rows; 309 in `fct_time_punches`). |
| Daily Labor Summary | Aggregated store-day labor metrics in `agg_labor_store_day` (40 rows, gross $2,507.50). |
| Productivity Scorecard | Weekly efficiency metrics published in `rpt_labor_productivity_weekly` (40 rows). |

## Metric Formulas & Thresholds

- **Daily Labor Cost Ratio** = `labor_cost` ÷ `gross_sales` reading `int_labor_cost` ($44,151.50 across 40 rows, avg $1,103.79) and `int_daily_store_sales` ($3,814.37 across 40 rows).
- **Hourly Labor Productivity** = SUM(`gross_revenue`) ÷ SUM(`labor_hours`) reading `int_hourly_store_sales` ($48,678.72 across 93 rows) and `int_labor_hours` (1,956.50 hours across 32 rows).
- **Weekly Store Productivity Target** = Total sales ÷ scheduled hours via `rpt_labor_productivity_weekly` ($2,880.00 total across 40 rows, benchmark avg $72.00/unit).
- **Overtime Variance** = Total punch duration exceeding template shifts from `rpt_overtime_weekly` (40 rows) across 112 active `employees` and 6 `job_roles`.

## Model Pipeline & Table Status

| Stored Table | Purpose | Contains Data |
| --- | --- | --- |
| `sbx_tom_labor_model` | Optimization model core parameters and weights | No (0 rows) |
| `sbx_tom_labor_model_features` | Store-level staffing input feature vectors | No (0 rows) |
| `sbx_tom_labor_model_scores` | Optimization efficiency and scheduling scores | No (0 rows) |
| `rpt_labor_productivity_weekly` | Production reporting labor productivity mart | Yes (40 rows) |
| `rpt_labor_vs_sales_daily` | Production reporting daily labor vs sales | Yes (40 rows) |

## Reporting Caveats

- Sandbox model tables (`sbx_tom_labor_model`, `_features`, `_scores`) contain 0 rows; production queries must target `agg_labor_store_day` or `rpt_labor_productivity_weekly`.
- Staging shift boundaries in `stg_sched_shifts` run from 2026-08-08 05:30 to 2026-08-12 13:00 across 20 stores in `America/Los_Angeles`.
- Baseline `shift_templates` (9 rows) define shift starts between 05:30 and 13:00; off-schedule intervals require manual mapping against `shift_assignments` (791 rows).
- `labor_daily_summary_by_store` only contains 8 rows for date 2026-08-07; multi-day analyses must utilize `agg_labor_store_day` (20260808 to 20260812).