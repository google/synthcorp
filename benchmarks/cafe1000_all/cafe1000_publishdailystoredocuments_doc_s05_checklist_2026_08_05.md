# Store s05 Operational Checklist & Settlement Reference

Operational checklist controls for store s05 covering opening tasks, register settlement verification, and sanitation routines for 2026-08-01 through 2026-08-05 in America/Los_Angeles.

## Terminology

| Term | Definition |
| --- | --- |
| Opening checklist | Morning sequence prior to 05:30 shift start covering grinder calibration and cold-holding temperature logging. |
| Z-report | End-of-day register settlement batch stored in `pos_s05_z_reports` (8 total rows). |
| Drawer reconciliation | End-of-shift verification matching `cash_drawer_counts` against tenders in `register_reconciliations`. |
| Sanitation routine | Food-contact hygiene inspections logged directly to `sanitation_checks` (80 chain-wide rows). |

## Bespoke Metrics & Thresholds

- **Grinder Calibration Setting** = `grinder_calibrations.calibration_value`. Opening routine acceptable tolerance ranges between 18.0 and 38.0.
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) - SUM(`pos_s05_tickets.total_amount`). Baseline variance is $190.93 across 341 tickets ($3,130.87) and 327 tenders ($3,321.80).
- **Line Attach Ratio** = COUNT(`pos_s05_ticket_items.id`) / COUNT(`pos_s05_tickets.id`). Baseline average is 2.23 (762 items across 341 tickets).
- **Settlement Verification Count** = COUNT(`pos_s05_z_reports.id`). Expected 2 per day for dual-register closeouts; exactly 8 records exist between 2026-08-01 and 2026-08-04.

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; completion compliance must be queried via underlying operational logs (`sanitation_checks`, `temperature_readings`, and `register_reconciliations`).
- `pos_s05_z_reports` contains data only for 2026-08-01 through 2026-08-04; closing batches for 2026-08-05 are unposted as of the 15:30:00 simulation cutoff.
- Shift assignments begin at 05:30 per `shift_templates`; checklist actions logged before shift start do not link to `shift_assignments`.
- Total tender gross ($3,321.80) exceeds ticket gross ($3,130.87) across store s05; this reflects recorded tips or tender adjustments and is not an unverified overage.