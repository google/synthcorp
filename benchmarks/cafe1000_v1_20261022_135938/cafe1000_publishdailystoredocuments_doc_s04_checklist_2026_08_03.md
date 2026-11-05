# Store s04 Opening and Closing Checklist Reference

Operational verification rules for Store s04 based on system state as of 2026-08-03 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement balancing report; 4 rows recorded in `pos_s04_z_reports`. |
| Grinder Calibration | Opening dialing routine logged in `grinder_calibrations` with shot times spanning 18.0 to 35.0 seconds. |
| Sanitation Check | Routine food safety check recorded across shifts in `sanitation_checks` (48 network-wide entries). |
| Drawer Count | Cash reconciliation count logged in `cash_drawer_counts` during opening and closing sessions. |

## Bespoke Metric Formulas

- **Register Settlement Variance** = `closing_cash` − (`opening_cash` + `cash_sales`) from `register_reconciliations`; must equal 0.00 to close cleanly.
- **Tender-to-Sales Ratio** = SUM(`amount`) from `pos_s04_tenders` ($1,719.28 across 150 rows) ÷ SUM(`total`) from `pos_s04_tickets` ($1,622.17 across 161 rows).
- **Average Ticket Value** = SUM(`total`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; baseline is $10.08.
- **Grinder Dial-in Range** = `calibration_seconds` in `grinder_calibrations`; valid range is between 18.0 and 35.0 seconds.

## Status Encodings

| Stored Value | Meaning | Counts Toward Checklist Completion |
| --- | --- | --- |
| `CLOSED` | Shift session reconciled and drawer balanced in `register_sessions`. | Yes |
| `OPEN` | Active register session initialized during morning checklist. | No |
| `PASSED` | Unit temperature or sanitation check within health threshold. | Yes |
| `FAILED` | Excursion detected; corrective action required before operation. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive compliance directly from `pos_s04_z_reports`, `sanitation_checks`, and `register_reconciliations`.
- `pos_s04_z_reports` contains 4 records covering 2026-08-01 through 2026-08-02; closing checklist verification for 2026-08-03 is incomplete prior to evening close.
- Gross tender sum ($1,719.28) exceeds ticket total ($1,622.17) in `pos_s04` data because tender records include tips collected at settlement.
- Opening shift templates begin at 05:30; any checklists timestamped before 05:30 America/Los_Angeles map to the previous business cycle.