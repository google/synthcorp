# Store s01 Opening and Closing Checklist

Operational verification for store s01 across opening routines, register settlement, and sanitation as of simulation timestamp 2026-08-02 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-session register tape from `pos_s01_z_reports`; verifies terminal settlement totals. |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` across 36 network sessions. |
| Sanitation Check | Food safety and station hygiene verification logged in `sanitation_checks` (32 network records). |
| Grinder Calibration | Espresso dial-in logged in `grinder_calibrations` with settings spanning 18.0 to 35.0. |

## 2. Bespoke Metrics and Thresholds

- **Tender Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total_amount`). For store s01, tenders sum to $1,472.97 (137 records) against $1,384.50 across 141 tickets.
- **Ticket Item Average** = SUM(`pos_s01_ticket_items.amount`) ÷ COUNT(`pos_s01_ticket_items.item_id`). Store s01 generated $1,426.75 across 334 ticket items, averaging $4.27.
- **Grinder Calibration Boundary** = `grinder_calibrations.calibration_value`. Dial-in settings must fall within the observed range of 18.0 to 35.0.
- **Drawer Reconciliation Delta** = `cash_drawer_counts.amount` − `register_reconciliations.amount`. Every register session requires matching rows in `cash_drawer_counts` and `register_reconciliations` (36 rows each).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on underlying activity logs (`pos_s01_z_reports`, `sanitation_checks`, `grinder_calibrations`).
- `pos_s01_z_reports` contains 3 records for 2026-08-01, reflecting multiple terminal closures rather than a single end-of-day store closing event.
- Network-wide register sessions and reconciliations span 2026-08-01 to 2026-08-02 across 18 registers, while store s01 raw POS tickets are only recorded for 2026-08-01.
- Earliest opening shift begins at 05:30 per `shift_templates`, which defines 9 scheduled templates across 122 shift assignments.