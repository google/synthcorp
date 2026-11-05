# Store s06 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record; Store s06 contains 8 rows in `pos_s06_z_reports` spanning 2026-08-01 to 2026-08-04. |
| Opening Checklist | Morning startup routine commencing at shift template `05:30`, verifying grinder dial settings and initial equipment logs. |
| Register Settlement | End-of-shift balancing comparing physical cash drawer tallies to recorded tenders in `pos_s06_tenders` and `register_reconciliations`. |
| Sanitation Routine | Station hygiene audit logged in `sanitation_checks` (80 enterprise rows from 2026-08-01 to 2026-08-05). |

## Settlement and Operational Metrics

- **Register Settlement Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). Store s06 logged $3,106.89 across 313 tenders against $2,926.69 across 327 tickets; daily threshold is $0.00 at Z-report generation.
- **Grinder Calibration Range** = Setting value in `grinder_calibrations.setting_value`. Store opening acceptance threshold is 18.0 to 38.0.
- **Ticket Item Settlement Base** = SUM(`pos_s06_ticket_items.amount`). Store s06 gross items sum to $3,030.75 across 703 items (average item $4.31).
- **Daily Temperature Compliance** = COUNT(`temperature_readings.reading_id`) per refrigeration unit; enterprise logs total 320 readings between 2026-08-01 and 2026-08-05.

## Checklist Encodings and Shift Schedules

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `05:30` | Earliest opening shift template start time; triggers opening tasks | Yes |
| `13:00` | Latest daytime shift template handoff time | Yes |
| `America/Los_Angeles` | Store operating time zone for all timestamp evaluations | Yes |
| `Z-Report` | Daily register closing audit batch (8 reports logged for s06) | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be audited via `pos_s06_z_reports`, `sanitation_checks`, and `grinder_calibrations`.
- `pos_s06_z_reports` covers through 2026-08-04 (8 batches); the 2026-08-05 close is unposted as of simulation timestamp `2026-08-05 15:30:00`.
- Store s06 tenders count 313 records totaling $3,106.89, whereas completed tickets count 327 records totaling $2,926.69 due to multi-tender and non-cash settlements.
- Shift assignments and reconciliations are recorded under store timezone `America/Los_Angeles` and must not be shifted to UTC accounting days.