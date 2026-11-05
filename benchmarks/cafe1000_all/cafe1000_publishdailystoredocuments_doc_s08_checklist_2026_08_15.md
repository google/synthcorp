# Store s08 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup procedures covering grinder dial-in and cash drawer verification. |
| Register Reconciliation | Balancing drawer physical cash against terminal records in `register_reconciliations`. |
| Z-Report | Daily register settlement export in `pos_s08_z_reports` closing out register sessions. |
| Sanitation Routine | Scheduled hygiene tasks in `sanitation_checks` and refrigeration monitoring in `temperature_readings`. |

## 2. Bespoke Metrics

- **Cash Variance** = `counted_cash` - `expected_cash` from `int_cash_variances`; network variance across 126 records totals -$15.00 (mean -$0.12).
- **Grinder Calibration Setting** = dial reading from `grinder_calibrations`; must fall within the verified operational range of 16.0 to 38.0.
- **Register Settlement Total** = SUM(`amount`) from `pos_s08_tenders`; Store s08 generated 28 Z-reports balancing 1,200 tenders ($13,621.68) against 1,244 tickets ($12,773.22).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance audits must query `sanitation_checks` (240 rows), `temperature_readings` (960 rows), and `grinder_calibrations` (242 rows) directly.
- Store s08 settlement logs in `pos_s08_z_reports` span 28 records from 2026-08-01 to 2026-08-14.
- Opening and closing shift windows derive from `shift_templates` spanning 05:30 to 13:00 in timezone `America/Los_Angeles`.
- Sanitation maintenance logs include 32 recorded `water_filter_changes` between 2026-08-07 and 2026-08-14.