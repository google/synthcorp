# Employee Handbook — Workforce & Payroll Reference

As of 2026-08-01 04:00:00: 14 active staff (`employees` hired 2026-07-25), 6 `job_roles`, 14 `employee_job_roles`, 6 `shift_templates` (start times 05:30 to 06:00), 4 `training_courses`, and 1 `pay_periods` record (2026-08-14).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Active Roster | The 14 staff members mapped across 6 `job_roles` (including Store Manager, Head Roaster, Shift Lead, Barista, Prep & Pastry Cook) via `employee_job_roles`. |
| Scheduled Shift | An entry in `shift_assignments` derived from the 6 standard `shift_templates`. |
| Worked Hours | Duration between clock-in and clock-out in `time_punches`, less unpaid intervals in `break_records`. |
| Shift Beverage | Barista entitlement to one free drink per shift, logged at 10:00 AM in `receipts` and `receipt_lines`. |
| Payroll Cycle | Biweekly processing linking `pay_periods` to `payroll_runs`, `payroll_lines`, and `payroll_deductions`. |

## 2. Metrics & Formulas

- **Individual Tip Share** = `tip_pools` daily total × (`tip_allocations.hours_worked` ÷ SUM(`tip_allocations.hours_worked`)) for staff in `job_roles` WHERE `tip_eligible = 1`.
- **Complimentary Beverage Valuation** = `receipt_lines` rows linked to `ZCOMP` receipts MUST record `unit_price = 0.00` and `line_total = 0.00`.
- **Net Payroll Disbursement** = Gross earnings in `payroll_lines` minus statutory and voluntary withholdings in `payroll_deductions` per `payroll_runs` batch.

## 3. Encodings & Flags

| Stored value | Meaning | Counts toward sales / pools |
| --- | --- | --- |
| `tip_eligible = 1` | Role participates in daily `tip_pools` distribution via `tip_allocations`. | Yes (Tip pool) |
| `tip_eligible = 0` | Salaried or non-service role excluded from `tip_allocations`. | No (Tip pool) |
| `ZCOMP` | Complimentary barista shift beverage receipt logged at 10:00 AM. | No (Gross revenue; unit count only) |

## 4. Reporting Caveats

- At simulation timestamp 2026-08-01 04:00:00, operational workforce tables (`shift_assignments`, `time_punches`, `break_records`, `time_off_requests`, `training_completions`, `tip_pools`, `tip_allocations`, `payroll_runs`, `payroll_lines`, `payroll_deductions`, `daily_labor_summary`) contain 0 rows.
- `ZCOMP` receipts post at 10:00 AM with `unit_price = 0.00` and `line_total = 0.00`; exclude `ZCOMP` when calculating paid average ticket so zero-dollar rows do not dilute revenue metrics.
- `pay_periods` holds 1 initialized period (dated 2026-08-14) with 0 executed `payroll_runs`.