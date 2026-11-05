# Store s08 Operational Checklist & Settlement Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening checklist | Shift routine verifying equipment readiness, grinder calibration (05:30 earliest template start), and opening drawer counts. |
| Closing checklist | EOD settlement routine executing register closure, Z-report generation, sanitation verification, and final temperature logging. |
| Z-Report | Final register settlement summary row stored in `pos_s08_z_reports` (2 records for 2026-08-01). |
| Register session | Cashier drawer assignment period logged in `register_sessions` (36 network records) and reconciled in `register_reconciliations`. |

## Metrics

- **Average Ticket Value** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`ticket_id`). Store s08 executed 83 tickets totaling $772.03 for a $9.30 average (items average $4.30 across 185 lines totaling $795.00).
- **Tender Settlement Total** = SUM(`pos_s08_tenders.amount`). Store s08 processed 82 tender records totaling $837.65 (average $10.22 per tender).
- **Grinder Calibration Threshold** = Calibration reading stored in `grinder_calibrations.setting_value`. Permitted equipment operational range is 18.0 to 35.0 across 32 system logs.
- **Sanitation Routine Completion** = Direct record count in `sanitation_checks` (32 system records across 2026-08-01 to 2026-08-02) and `temperature_readings` (128 logged records).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 records; checklist audits must evaluate physical log tables (`sanitation_checks`, `temperature_readings`, `grinder_calibrations`) against the 12 `store_task_templates`.
- POS data for store s08 spans only 2026-08-01 (83 tickets, 82 tenders, and 2 Z-reports); transactions after this date have not synced to `pos_s08_tickets`.
- Shift assignments operate against 9 templates starting between 05:30 (opening) and 13:00 (closing).
- Drawer reconciliations must balance against POS tenders ($837.65) rather than raw ticket gross amounts ($772.03) due to tip line differentials.