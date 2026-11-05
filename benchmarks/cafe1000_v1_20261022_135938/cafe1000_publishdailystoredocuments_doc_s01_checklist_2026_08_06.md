# Store s01 Opening and Closing Checklist Reference

Operational checklist standards, register settlement, and sanitation routines for Store s01 through 2026-08-06 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Mandatory pre-trading workflow: calibrations, initial till float verification, and equipment checks. |
| Z-Report | Final end-of-day register settlement balancing tender totals against drawer counts. |
| Register Reconciliation | Daily variance log comparing expected cash drawer totals to actual counted amounts in `cash_drawer_counts`. |
| Sanitation Check | Food-safety compliance log recording sanitation line completion and holding temperatures. |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `actual_amount` - `expected_amount` from `register_reconciliations`. Variance must equal $0.00 for clean sign-off.
- **Grinder Calibration Range** = Dial setting recorded in `grinder_calibrations`. Must fall strictly between 18.0 and 38.0.
- **Checklist Completion Rate** = Count of completed records in `sanitation_checks` (96 network-wide across the period) divided by scheduled sessions.
- **Store s01 Ticket Average** = SUM(`pos_s01_tickets.amount`) / COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline is $9.36 across 645 tickets ($6,037.62 gross volume).

## 3. Register & Settlement Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `reconciled` | Drawer balanced, counted float matches system totals | Yes |
| `open` | Active trading session in `register_sessions` (108 sessions logged) | No |
| `variance_flag` | Drawer disparity between `pos_s01_tenders` ($6,422.80) and drawer counts | Yes |
| `closed` | Z-report generated in `pos_s01_z_reports` (15 reports logged) | Yes |

## 4. Reporting Caveats

- Store s01 recorded 15 Z-reports in `pos_s01_z_reports` between 2026-08-01 and 2026-08-05; no closing Z-reports exist for 2026-08-06 prior to the 15:30:00 timestamp.
- `store_task_completions` contains 0 rows; opening/closing operational completions must be verified via proxy tables (`sanitation_checks` = 96 rows, `temperature_readings` = 384 rows, `register_reconciliations` = 108 rows).
- POS sync failures directly impact checklist close: 2 network errors logged in `pos_sync_errors` require manual ticket reconciliation against `pos_s01_tickets`.
- All timestamps evaluate within timezone America/Los_Angeles for shift assignments and checklist sign-offs.