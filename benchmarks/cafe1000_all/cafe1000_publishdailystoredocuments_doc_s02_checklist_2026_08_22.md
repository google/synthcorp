# Store s02 Opening and Closing Checklist Reference

Operational checklist execution, register balancing, and sanitation audit state for store s02 (Pacific Time, `America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s02_z_reports`. |
| Drawer Count | Cash reconciliation count logged per session in `cash_drawer_counts`. |
| Dial-in | Grinder calibration routine recorded in `grinder_calibrations`. |
| Sanitation Check | Daily sanitation and temperature routine logged in `sanitation_checks`. |

## Metrics and Formulas

- **Z-Report Settlement Balance** = SUM(`pos_s02_tenders.amount`); totals $31,283.68 across 2,582 tender lines matching 63 Z-reports (2026-08-01 through 2026-08-21).
- **Ticket Revenue** = SUM(`pos_s02_tickets.amount`); totals $29,485.75 across 2,676 tickets (average ticket $11.02).
- **Cash Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`; monitored systemwide via 252 records in `int_cash_variances`.
- **Dial-in Calibration Limits** = Target grind setting within [15.0, 38.0] read from `grinder_calibrations.setting`.

## Status and Template Encodings

| Stored value | Meaning | Checklist Complete |
| --- | --- | --- |
| `pos_s02_z_reports` | Register day closed; 63 session records verified. | Yes |
| `store_task_templates` | Core routine templates; 12 active definitions exist. | Yes |
| `pos_sync_errors` | POS uncommitted terminal state (10 systemwide records). | No |
| `temperature_readings` | Line refrigeration check passed (1,409 logs recorded). | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` have 0 rows; checklist verification queries must read `pos_s02_z_reports`, `sanitation_checks` (352 rows), and `grinder_calibrations` (354 rows).
- Opening shifts schedule at 05:30 (`shift_templates` window 05:30–13:00); opening tasks recorded after 06:00 count as late dial-in.
- Tender settlements ($31,283.68) exceed ticket sales ($29,485.75) due to tip adjustments and fees.
- Ground-truth reconciliation data terminates on 2026-08-21 prior to simulation timestamp 2026-08-22 15:30:00.