# Store s02 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification sequence before 05:30 shift template start covering grinder calibration and equipment temperatures. |
| Z-Report Settlement | Register settlement verification logged in `pos_s02_z_reports` (66 rows totaling $33,235.52 across 2,706 tenders). |
| Sanitation Check | Routine hygiene inspection logged in `sanitation_checks` (368 rows network-wide, 2026-08-01 to 2026-08-23). |
| Grinder Calibration | Morning dial-in test logged in `grinder_calibrations` (370 rows) to ensure grind consistency. |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.cash_amount` − `register_reconciliations.expected_amount`. Variance threshold is $0.00 across 414 drawer reconciliations.
- **Grinder Dial-In Setting** = `grinder_calibrations.setting`. Operational calibration threshold is between 15.0 and 38.0.
- **Z-Report Tender Balancing** = SUM(`pos_s02_tenders.amount`) − `pos_s02_z_reports.total_amount`. Target variance is $0.00 across 2,803 tickets and 66 Z-reports.
- **Daily Sanitation Compliance** = COUNT(`sanitation_checks.check_id`) per store-day; evaluated against the 368 total checks recorded from 2026-08-01 to 2026-08-23.

## 3. Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; task verification queries must join operational tables directly (`sanitation_checks`, `temperature_readings` with 1,473 rows, and `pos_s02_z_reports`).
- Store s02 operates strictly in the `America/Los_Angeles` time zone with opening shift templates starting at 05:30 and midday shift templates starting at 13:00.
- Store s02 settlement history in `pos_s02_z_reports` runs from 2026-08-01 to 2026-08-22; closing records for 2026-08-23 are unclosed as of simulation timestamp 2026-08-23 15:30:00.
- Water filtration checklist logs rely on `water_filter_changes` (48 rows), which only contains entries between 2026-08-07 and 2026-08-21.