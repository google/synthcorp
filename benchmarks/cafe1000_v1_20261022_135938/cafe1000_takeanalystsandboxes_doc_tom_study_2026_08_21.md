# Tom Labor Productivity & Staffing Optimization Model

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Punch | Recorded entry in `time_punches` (1,295 rows) tracking actual worked start and end timestamps against `shift_assignments`. |
| Scheduled Shift | Planned store staffing allocation stored in `sched_shifts` (1,233 rows) mapped against `shift_templates` (9 templates, 05:30 to 13:00). |
| Labor Hour Base | Cumulative store labor duration aggregated in `int_labor_hours` (88 rows, 5,508.00 total hours across 2026-08-08 to 2026-08-19). |
| Productivity Weekly Pack | Weekly store productivity report roll-up stored in `rpt_labor_productivity_weekly` (104 rows, $14,208.00 cumulative metric value). |

## 2. Bespoke Formulas & Thresholds

- **Sales Per Labor Hour (SPLH)**: SUM(`receipts.total_amount`) ÷ SUM(`int_labor_hours.regular_hours` + `int_labor_hours.overtime_hours`), evaluated store-day.
- **Labor Cost Ratio**: SUM(`int_labor_cost.total_cost`) ÷ SUM(`int_daily_store_sales.gross_sales`); alerts trigger when exceeding the corporate target threshold of 0.28.
- **Schedule Adherence Efficiency**: (SUM(`sched_time_clock.duration_minutes`) ÷ SUM(`sched_shifts.duration_minutes`)) × 100; flagged non-compliant below 95.0%.
- **Weekly Overtime Alert**: Triggered when individual hours in `rpt_overtime_weekly` (104 records) exceed 40.0 hours within a single pay period.

## 3. Status Encodings

| Stored value | Meaning | Included in labor optimization scores |
| --- | --- | --- |
| `ACTIVE_L2` | Active labor assignment validated against store clock | Yes |
| `ZREL` | Release/reconciled punch line tied to closed register session | Yes |
| `UNPAID_BRK` | Unpaid break deduction recorded in `break_records` (1,295 rows) | No |
| `PENDING_REV` | Exception punch flagged for manager review or missing punch-out | No |

## 4. Reporting Caveats

- Sandbox model tables `sbx_tom_labor_model`, `sbx_tom_labor_model_features`, and `sbx_tom_labor_model_scores` currently hold 0 rows as of 2026-08-21 14:00:00.
- Production staffing metrics must source upstream tables `int_labor_hours` (88 rows), `agg_labor_store_day` (104 rows, 6,617.00 hours), and `ops_mart_labor_daily` (72 rows).
- Operational scheduling covers 26 stores and 112 employees strictly in timezone `America/Los_Angeles`.
- Historical punch reconciliations in `stg_sched_shifts` (816 rows) span only 2026-08-08 05:30 through 2026-08-20 13:00.