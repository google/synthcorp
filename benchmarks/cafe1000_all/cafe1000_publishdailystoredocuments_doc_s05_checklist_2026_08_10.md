# Store s05 Opening and Closing Operational Reference

Operational procedures, register settlement verification, and sanitation logs for Store s05 across the 2026-08-01 through 2026-08-10 operational window.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning routine starting at shift template window 05:30 (`America/Los_Angeles`), requiring equipment dial-in and temperature logging. |
| Z-Report | Final end-of-day register settlement record in `pos_s05_z_reports` reconciling daily drawer balance against tenders. |
| Grinder Calibration | Espresso calibration logged in `grinder_calibrations`, required before opening service. |
| Sanitation Check | Hygiene and clean-down protocol recorded in `sanitation_checks` during mid-day and closing cycles. |

## Bespoke Metrics

- **Register Settlement Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_z_reports.gross_sales`). Evaluated per terminal at session close.
- **Grinder Dial-In Compliance** = `grinder_calibrations.setting_value` within established operating tolerance [16.0, 38.0].
- **Opening Temp Verification** = `temperature_readings.temp_value` logged prior to morning trade across equipment units in `equipment`.

## Status Encodings

| Stored value | Meaning | Counts toward register close |
| --- | --- | --- |
| `CLOSED` | Register session settled and verified with Z-report. | Yes |
| `OPEN` | Active register session during operating hours. | No |
| `ZREL` | Zero-revenue loyalty reward redemption ticket. | Yes |

## Reporting Caveats

- `pos_s05_z_reports` contains 18 records spanning 2026-08-01 to 2026-08-09; August 10 closing reports are unfinalized as of simulation timestamp 2026-08-10 15:30:00.
- `store_tasks` and `store_task_completions` contain 0 rows; task verification must join directly to `sanitation_checks` (160 system rows) and `temperature_readings` (640 system rows).
- Total Store s05 tender gross ($7,716.04 across 723 rows in `pos_s05_tenders`) exceeds ticket item gross ($7,321.97 across 752 rows in `pos_s05_tickets`) due to tip allocations and electronic processing adjustments.
- Shift scheduling operates from 05:30 template starts; transactions prior to drawer reconciliation map strictly to the active opening session.