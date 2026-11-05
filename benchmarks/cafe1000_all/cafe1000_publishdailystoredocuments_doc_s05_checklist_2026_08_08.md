# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register closure record in `pos_s05_z_reports`; commits drawer reconciliation. |
| Register Session | Terminal operating window recorded in `register_sessions` (144 system-wide rows). |
| Sanitation Check | Food-contact surface and station hygiene inspection logged in `sanitation_checks` (128 rows). |
| Dial-in Calibration | Morning espresso grinder adjustment recorded in `grinder_calibrations` (128 rows). |

## 2. Settlement & Sanitation Metrics

- **Average Ticket Amount** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline is $9.14 across 598 tickets totaling $5,464.88.
- **Tender Settlement Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_ticket_items.amount`). Store s05 tender gross is $5,802.39 (576 records) against $5,630.25 line-item gross (1,314 records).
- **Z-Report Daily Run Compliance** = COUNT(`pos_s05_z_reports.report_id`) ÷ elapsed operational days. Store s05 executed exactly 14 reports across 7 operational days (2026-08-01 to 2026-08-07), meeting the target of 2 reports per day.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`. Values must strictly fall within the range of 17.0 to 38.0.
- **Equipment Temperature Compliance** = COUNT(`temperature_readings.reading_id`). Network baseline requires adherence across all 512 logged readings.

## 3. Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; task checklist compliance must be audited via `sanitation_checks` (128 rows), `temperature_readings` (512 rows), and `pos_s05_z_reports` (14 rows).
- Store s05 operating shifts adhere to `shift_templates` spanning 05:30 to 13:00 under the `America/Los_Angeles` timezone.
- `pos_s05_z_reports` only cover 2026-08-01 through 2026-08-07; reconciliation for 2026-08-08 is pending as the simulation timestamp is 2026-08-08 15:30:00.
- `water_filter_changes` has 16 records executed exclusively on 2026-08-07; filter checks are periodic milestones and do not appear in daily checklist logs.