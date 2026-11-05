# ShiftWise Scheduling Landing Zone Reference

Operational snapshot at 2026-08-01 05:00:00 across all 12 `sched_*` raw landing tables.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift UUID | Primary key in `sched_shifts` joining `sched_shift_swaps`, `sched_time_clock`, and `sched_open_shifts`. |
| Time Punch | Raw clock-in and clock-out telemetry captured in `sched_time_clock`. |
| Break Record | Duration and meal/rest segment logged in `sched_breaks` referencing `sched_time_clock.punch_id`. |
| Open Shift | Unclaimed scheduled slot in `sched_open_shifts` available for assignment or swap. |

## 2. Metric Formulas

- **Shift Variance Minutes** = `EXTRACT(EPOCH FROM (clock_out - clock_in) - (scheduled_end - scheduled_start)) / 60`, reading `sched_time_clock.clock_in`, `sched_time_clock.clock_out`, `sched_shifts.scheduled_start`, and `sched_shifts.scheduled_end`. Flag when variance exceeds ±15 minutes.
- **Break Compliance Rate** = COUNT(`sched_breaks.break_id` where `duration_minutes >= 30`) ÷ COUNT(`sched_shifts.shift_id` where scheduled duration > 5 hours). Target: 1.00.
- **Labor Budget Utilization** = SUM(`sched_time_clock.actual_cost`) ÷ SUM(`sched_labor_budgets.budget_amount`). Threshold: alert at > 1.05.
- **Swap Fulfillment Rate** = COUNT(`sched_shift_swaps` with status `APPROVED`) ÷ COUNT(`sched_shift_swaps.swap_id`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward worked labor |
| --- | --- | --- |
| `PUBLISHED` | Active finalized schedule in `sched_schedule_versions`. | Yes |
| `DRAFT` | Unreleased roster in `sched_schedule_versions`. | No |
| `APPROVED` | Authorized peer trade in `sched_shift_swaps`. | Yes |
| `PENDING` | Unreviewed request in `sched_shift_swaps`. | No |
| `PUNCHED` | Verified physical punch in `sched_time_clock`. | Yes |
| `MISSED` | Unpaired punch in `sched_time_clock`. | No |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, all 12 raw landing zone tables (`sched_locations`, `sched_positions`, `sched_employees`, `sched_shifts`, `sched_shift_swaps`, `sched_availability`, `sched_time_clock`, `sched_breaks`, `sched_schedule_versions`, `sched_labor_budgets`, `sched_notifications`, `sched_open_shifts`) contain exactly 0 rows.
- Ingestion joins require mapping `sched_locations.store_id` against 20 `stores` and `sched_employees.employee_id` against 112 core `employees`.
- Planned rosters must align with the 9 core `shift_templates` running between window 05:30 and 13:00.
- Telemetry punches spanning midnight roll into the business day anchored by `clock_in`.