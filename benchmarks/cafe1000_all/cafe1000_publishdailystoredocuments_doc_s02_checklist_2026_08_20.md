# Store s02 Opening and Closing Checklist Reference

Operational checklist and settlement verification records for Store s02 (`America/Los_Angeles`), tracking 2,403 tickets ($25,673.63 gross) and 57 register settlement reports across 2026-08-01 to 2026-08-19.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Shift settlement and tender verification record stored in `pos_s02_z_reports`. |
| Drawer Count | Cash drawer balancing audit stored in `cash_drawer_counts` (360 rows system-wide). |
| Grinder Calibration | Morning opening dial-in recorded in `grinder_calibrations` (322 total rows). |
| Sanitation Check | Food safety and sanitation routine logged in `sanitation_checks` (320 rows). |

## Operational Metric Formulas and Thresholds

- **Drawer Cash Variance** = `actual_amount` − `expected_amount` sourced from `cash_drawer_counts`; portfolio cash variance across 216 records in `int_cash_variances` totals -$26.00 (mean -$0.12).
- **Store s02 Average Ticket** = `gross_sales` ÷ `tickets` from `pos_s02_tickets`; Store s02 benchmark is $10.68 across 2,403 tickets.
- **Store s02 Average Tender** = `amount` ÷ `tenders` from `pos_s02_tenders`; Store s02 benchmark is $11.76 across 2,316 tenders ($27,226.77 total).
- **Grinder Calibration Threshold** = `calibration_setting` in `grinder_calibrations`; dial-in values must strictly fall between 15.0 and 38.0.

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist verification cannot be queried from task tables and must be evaluated against physical logs (`sanitation_checks`: 320 rows; `temperature_readings`: 1,281 rows).
- `pos_s02_z_reports` contains exactly 57 records spanning 2026-08-01 to 2026-08-19 (3 reconciliation sessions per day for Store s02).
- Shift opening routines start at 05:30 and closing transitions map to 13:00 based on the 9 defined configurations in `shift_templates`.
- Register settlement queries must account for 9 unresolved POS synchronization incidents recorded in `pos_sync_errors`.