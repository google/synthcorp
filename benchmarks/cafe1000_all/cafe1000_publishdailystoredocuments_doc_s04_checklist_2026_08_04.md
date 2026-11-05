# Store s04 Opening and Closing Checklist Reference

Operational checklist standards, register settlement rules, and sanitation audit baselines for Store s04 (Pacific Time, `America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification logged before POS activation; covers equipment calibration and drawer initial float. |
| Z-Report | Final end-of-day register closure report generated in `pos_s04_z_reports` reconciling daily drawer balance. |
| Register Reconciliation | Matching stored session tenders against physical cash counts in `register_reconciliations`. |
| Sanitation Check | Daily routine verification recorded in `sanitation_checks` covering food safety areas. |

## 2. Bespoke Metrics & Thresholds

- **Register Settlement Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Acceptable variance threshold is exactly $0.00.
- **Grinder Calibration Range** = Verified grind setting in `grinder_calibrations`; must remain between 18.0 and 38.0.
- **Store s04 Ticket Average** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Baseline across 251 tickets is $9.81 (Gross: $2,461.30).
- **Tender Realization Rate** = SUM(`pos_s04_tenders.amount`) across 235 tenders ($2,592.01) divided by 251 tickets; target is 1.05.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s04_z_reports` (6 rows) | Executed end-of-day register closures (2026-08-01 to 2026-08-03). | Yes |
| `register_sessions` (72 rows) | Active or closed register work periods across network. | Yes |
| `sanitation_checks` (64 rows) | Network sanitation logs completed (2026-08-01 to 2026-08-04). | Yes |
| `pos_sync_errors` (2 rows) | POS communication mismatch exceptions. | No |

## 4. Reporting Caveats

- Store s04 operates under timezone `America/Los_Angeles`; operational checklist dates align to local business day boundaries, not UTC.
- Raw POS exports for s04 cover 251 tickets, 582 line items ($2,532.50), and 235 tender records; discrepancy between ticket total and tender volume reflects split or multi-tender settlement.
- `pos_s04_z_reports` contains 6 completed records between 2026-08-01 and 2026-08-03; 2026-08-04 closing records remain pending final cut-off.
- Network-level task completion tables (`store_tasks`, `store_task_completions`) contain 0 rows; sanitation routines must be audited directly via `sanitation_checks` and `temperature_readings` (256 rows).