# Head Office Labor and Scheduling Report - Week Ending 2026-08-14 18:00:00

Reference guide for querying scheduled shifts, actual time punches, overtime, and labor productivity across 20 stores and 112 employees.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Punched Shift | Clock record in `fct_time_punches` (374 rows) linked to `stg_sched_time_clock`. |
| Scheduled Shift | Planned store assignment in `shift_assignments` (852 rows) or `stg_sched_shifts` (374 rows). |
| Overtime Entry | Weekly overtime record flagged in `rpt_overtime_weekly` (48 rows, stores 1 to 48). |
| Productivity Run | Labor efficiency record captured in `rpt_labor_productivity_weekly` (48 rows). |

## 2. Bespoke Formulas and Thresholds

- **Scheduled vs Punched Variance** = `int_labor_hours.punched_hours` − `int_labor_hours.scheduled_hours`; evaluated over 40 records in `int_labor_hours` totaling 2,481.50 hours.
- **Weekly Labor Productivity** = SUM(`int_orders_all_channels.gross_revenue`) ÷ SUM(`int_labor_hours.punched_hours`); tracked in `rpt_labor_productivity_weekly` with $4,032.00 total gross value across 48 rows ($84.00/hr average ticket amount).
- **Labor Cost Ratio** = `int_labor_cost.total_cost` ÷ `fin_mart_daily_sales.gross_sales`; aggregate cost is $53,501.00 across 48 rows in `int_labor_cost`.
- **Overtime Alert Threshold** = Punched hours > 40.0 hours per employee per pay period (`dim_employee` count: 112); tracked weekly in `rpt_overtime_weekly`.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Labor Hours |
| --- | --- | --- |
| `05:30` | Earliest scheduled template start in `shift_templates` | Yes |
| `13:00` | Latest scheduled template start in `shift_templates` | Yes |
| `1` | Approved time off activity in `pplhr_time_off_activities` | No |
| `9` | Time off activity threshold limit (9 rows) | No |

## 4. Reporting Caveats

- Shift coverage in `stg_sched_shifts` covers 374 shifts strictly between 2026-08-08 05:30 and 2026-08-13 13:00; partial shifts on 2026-08-14 remain unclosed at report run time (17:00:00).
- Historical labor punches from prior pay periods reside in archive tables (`fct_time_punches_2026_05`, `_06`, `_07` with 477 rows each) and must not be joined into current weekly marts.
- Store timezones default to `America/Los_Angeles` across all 20 locations; punches near midnight must align to the local store business date rather than UTC.
- Franchise store daily labor (`fr_f01_daily_labor` through `fr_f12_daily_labor`, 13 rows each) reports separately from corporate store summaries (`labor_daily_summary_by_store`, 16 rows).