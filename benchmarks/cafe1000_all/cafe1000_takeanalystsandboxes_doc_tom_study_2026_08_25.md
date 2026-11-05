# Tom Labor Productivity & Staffing Optimization Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Labor Hours | Cumulative worked hours in `int_labor_hours` (120 rows, gross 7,476.00). |
| Labor Cost | Shift payroll expenses stored in `int_labor_cost` (136 rows, gross $150,038.75). |
| Scheduled Shift | Assigned staff intervals logged in `sched_shifts` (1,476 rows). |
| Productivity Run | Aggregated store output in `rpt_labor_productivity_weekly` (136 rows, gross $20,352.00). |

## 2. Bespoke Metrics & Formulas

- **Sales per Labor Hour (SPLH)** = SUM(`gross_revenue`) ÷ SUM(`regular_hours` + `overtime_hours`), reading `int_daily_store_sales` ($12,123.76 gross across 120 rows) and `int_labor_hours`.
- **Labor Cost Ratio** = SUM(`labor_cost_amount`) ÷ SUM(`net_sales`), reading `int_labor_cost` ($150,038.75 gross) against sales summaries; average ticket is $1,103.23.
- **Weekly Scheduling Productivity** = SUM(`total_sales`) ÷ SUM(`actual_hours`), reading `rpt_labor_productivity_weekly` with an average score of $149.65.
- **Overtime Alert** = Flag triggered when `overtime_hours` > 0 in `rpt_overtime_weekly` (136 rows, index 1 to 136).

## 3. Status Encodings

| Stored value | Meaning | Counts in labor model |
| --- | --- | --- |
| `ACTIVE` | Current active staff in `dim_employee` (112 employees across 6 job roles). | Yes |
| `ZREL` | Excluded member status code identified across daily audit views. | No |
| `1` | Valid punch status entry in `fct_time_punches` (1,059 total punch rows). | Yes |

## 4. Reporting Caveats

- Model sandbox tables `sbx_tom_labor_model`, `sbx_tom_labor_model_features`, and `sbx_tom_labor_model_scores` contain 0 rows as of simulation timestamp 2026-08-25 14:00:00.
- Production labor summaries cover 2026-08-08 through 2026-08-24; table `labor_daily_summary_by_store` spans 2026-08-07 to 2026-08-21.
- Raw time tracking in `sched_time_clock` (1,476 rows) exceeds downstream modeled punches in `fct_time_punches` (1,059 rows).
- Store scope is restricted to 26 stores in `stores` (27 in `dim_store`), all operating strictly under timezone `America/Los_Angeles`.