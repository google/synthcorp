# Store s03 Opening and Closing Checklist Reference

Operational checklist execution and register settlement verification for Store s03 across the active operational window (2026-08-01 through 2026-08-15).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final daily register settlement summary logged in `pos_s03_z_reports` (28 rows from 2026-08-01 to 2026-08-14). |
| Register Session | Shift-level register activation period recorded in `register_sessions` (270 network rows). |
| Cash Drawer Count | Physical count entry mapped in `cash_drawer_counts` (270 network rows). |
| Sanitation Check | Hygiene routine inspection logged in `sanitation_checks` (240 network rows). |
| Calibration Event | Burr setting verification captured in `grinder_calibrations` (242 network rows). |

## Metrics and Thresholds

- **s03 Ticket Average** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline is $10.44 ($11,838.23 gross revenue across 1,134 tickets).
- **s03 Ticket Items Ratio** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 average is 2.42 items/ticket (2,739 items, $12,205.55 gross total).
- **Cash Discrepancy** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Network aggregate in `int_cash_variances` is -$15.00 across 126 records (-$0.12 average).
- **Grinder Calibration Boundary** = Burr setting range between 16.0 (minimum) and 38.0 (maximum) in `grinder_calibrations`.
- **Shift Opening Window** = Shift start window between 05:30 and 13:00 defined in `shift_templates` (9 templates, 905 `shift_assignments`).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on downstream logs (`sanitation_checks`, `temperature_readings` with 960 rows, and `pos_s03_z_reports`).
- `pos_s03_z_reports` covers 28 runs through 2026-08-14; settlements for 2026-08-15 remain unfinalized until night close.
- 7 POS synchronization exceptions exist network-wide in `pos_sync_errors`; un-synchronized registers are excluded from `int_cash_variances`.
- Store s03 tender gross in `pos_s03_tenders` ($12,581.20 over 1,089 tenders) exceeds ticket gross ($11,838.23) due to tips and tax handling.