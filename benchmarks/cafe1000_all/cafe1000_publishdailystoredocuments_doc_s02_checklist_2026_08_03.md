# Store s02 Opening and Closing Checklist Reference

Operational tracking for Store s02 across the window 2026-08-01 to 2026-08-03 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement record stored in `pos_s02_z_reports` (6 rows across 2026-08-01 and 2026-08-02). |
| Cash Drawer Count | Physical cash audit logged in `cash_drawer_counts` against register balance. |
| Sanitation Check | Daily hygiene and sanitation verification logged in `sanitation_checks` (48 rows total). |
| Grinder Calibration | Espresso grind dial-in setting recorded in `grinder_calibrations`. |

## 2. Operational Metrics and Thresholds

- **Tender Variance** = SUM(`amount`) from `pos_s02_tenders` ($2,337.67 across 246 rows) − SUM(`total_amount`) from `pos_s02_tickets` ($2,182.40 across 255 rows).
- **Ticket Item Average** = SUM(`price`) / COUNT(`pos_s02_ticket_items`) = $2,256.50 / 530 rows ($4.26 average).
- **Grinder Dial-In Tolerance** = Setting stored in `grinder_calibrations` must fall within 18.0 to 35.0.
- **Operating Shift Schedule** = Earliest opening shift begins at 05:30; latest shift assignment begins at 13:00 from `shift_templates`.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklists must be verified via `sanitation_checks` (48 rows) and `temperature_readings` (192 rows).
- `pos_s02_z_reports` has records only through 2026-08-02 (6 rows total); 2026-08-03 closing settlement is not finalized as of 15:30:00.
- `pos_s02_tickets` records 255 tickets while `pos_s02_tenders` contains 246 entries, leaving 9 tickets without tender rows.
- Store s02 register settlements participate in network register pools totaling 54 `register_sessions`, 54 `cash_drawer_counts`, and 54 `register_reconciliations` across 18 registers.