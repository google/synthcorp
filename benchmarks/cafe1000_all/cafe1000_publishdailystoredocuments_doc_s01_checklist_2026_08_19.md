# Store s01 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement generated in `pos_s01_z_reports` closing register sessions. |
| Grinder Dial-In | Morning equipment calibration logged in `grinder_calibrations` prior to opening. |
| Sanitation Check | Food safety and cleaning verification record logged in `sanitation_checks`. |
| Tender Settlement | Register reconciliation matching payment records in `pos_s01_tenders` against drawer totals. |

## 2. Metrics and Thresholds

- **Z-Report Settled Sales** = SUM(`pos_s01_tickets.total_amount`), evaluating to $24,946.16 across 2,321 tickets (average $10.75) across 54 completed Z-reports.
- **Tender Settlement Total** = SUM(`pos_s01_tenders.amount`), evaluating to $26,579.83 across 2,250 tender records (average $11.81).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` between 15.0 and 38.0 across 306 recorded calibration events.
- **Opening Shift Window** = Earliest opening schedule begins at 05:30 as defined in `shift_templates`.

## 3. Reporting Caveats

- `pos_s01_z_reports` has 54 records spanning 2026-08-01 through 2026-08-18; closing settlement for 2026-08-19 is unposted at the 2026-08-19 15:30:00 simulation timestamp.
- Relational tables `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on 12 templates in `store_task_templates` and operational logs in `sanitation_checks` (304 chain-wide rows).
- Total tender count in `pos_s01_tenders` (2,250 rows) does not match ticket volume in `pos_s01_tickets` (2,321 rows) due to split payments and non-tendered ticket voids.
- Opening checklist equipment logs require joining `temperature_readings` (1,217 rows) and `water_filter_changes` (32 rows between 2026-08-07 and 2026-08-14).