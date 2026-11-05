# Store s06 Opening and Closing Checklist Reference

Operational checklist covering morning open (shift start 05:30 America/Los_Angeles), register settlements, and sanitation routines for Store s06.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Tasks verifying equipment readiness and initial float before 05:30 shift opening. |
| Z-Report | Final end-of-day register settlement exported to `pos_s06_z_reports` (44 recorded batches). |
| Register Settlement | Verification matching counted drawer cash against register reconciliation totals. |
| Sanitation Routine | Daily hygiene audits logged in `sanitation_checks` and cold-holding checks in `temperature_readings`. |

## Metrics and Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Network net variance is `-$34.00` across 270 records (average `-$0.13`); absolute variance > `$5.00` requires shift lead sign-off.
- **Daily Net Register Sales** = SUM(`pos_s06_tickets.gross_amount`). Store s06 gross revenue is `$20,976.93` across 1,848 tickets (average ticket `$11.35`).
- **Tender Settlement Total** = SUM(`pos_s06_tenders.amount`). Store s06 processed 1,785 tender records totaling `$22,350.95` (average `$12.52`).
- **Sanitation Log Compliance** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'PASSED'` ÷ COUNT(`sanitation_checks.check_id`). Network logged 368 sanitation checks from 2026-08-01 through 2026-08-23.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASSED` | Checklist item or sanitation inspection verified within parameters. | Yes |
| `FAILED` | Inspection out of tolerance; triggers corrective action. | No |
| `RECONCILED` | Register cash drawer verified against settlement expectation. | Yes |
| `OPEN` | Shift or drawer session actively running; settlement pending. | No |

## Reporting Caveats

- Store s06 generated exactly 44 `pos_s06_z_reports` across 22 operating days (2026-08-01 to 2026-08-22), reflecting exactly 2 register settlements per day.
- Table `store_tasks` and `store_task_completions` contain 0 rows; task compliance queries must inspect `pos_s06_z_reports`, `cash_drawer_counts` (414 rows), and `sanitation_checks` (368 rows).
- Simulation cutoff is 2026-08-23 15:30:00 America/Los_Angeles; evening closing checklists and Z-reports for 2026-08-23 post after cutoff.