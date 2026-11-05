# Store s04 Opening and Closing Checklist Reference

Operational verification rules for Store s04 covering opening procedures, register settlement, and sanitation protocols as of 2026-08-07 15:30:00 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closure report in `pos_s04_z_reports` (12 records logged). |
| Dial Calibration | Morning grind setting logged in `grinder_calibrations`; allowed interval is 18.0 to 38.0. |
| Sanitation Check | Daily hygiene and cleaning routine entry logged in `sanitation_checks` (112 chain-wide rows). |
| Shift Assignment | Scheduled work block matching `shift_templates` (earliest open 05:30, changeover 13:00). |

## Metrics and Thresholds

- **Tender Variance** = `SUM(pos_s04_tenders.amount)` − `SUM(pos_s04_tickets.total_amount)`. Across 2026-08-01 to 2026-08-06, gross tenders total $5,192.29 (479 rows) versus $4,941.68 across 510 tickets.
- **Average Ticket Baseline** = `SUM(total_amount)` ÷ `COUNT(ticket_id)` from `pos_s04_tickets`; threshold standard is $9.69.
- **Item Sales Baseline** = `SUM(price)` from `pos_s04_ticket_items`; evaluates to $5,086.50 across 1,174 items.
- **Calibration Tolerance** = Dial value from `grinder_calibrations.setting`; readings outside 18.0–38.0 fail morning inspection.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Completed register drawer session in `register_sessions`. | Yes |
| `OPEN` | Active morning register session prior to evening settlement. | No |
| `RECONCILED` | Balanced drawer count logged in `register_reconciliations`. | Yes |
| `UNRECONCILED` | Drawer variance pending store manager investigation. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must join `sanitation_checks`, `grinder_calibrations`, and `pos_s04_z_reports`.
- `pos_s04_z_reports` covers 2026-08-01 through 2026-08-06; the 2026-08-07 closing Z-report is absent due to the 15:30:00 simulation cutoff.
- Tender rows (479) do not match ticket rows (510); queries calculating settlement discrepancies must join on ticket identifiers rather than performing aggregate row-count comparisons.
- Shift assignments adhere to `America/Los_Angeles` time; opening shifts start at 05:30.