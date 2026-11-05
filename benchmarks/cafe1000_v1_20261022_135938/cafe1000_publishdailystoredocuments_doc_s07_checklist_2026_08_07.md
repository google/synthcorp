# Store s07 Opening and Closing Checklist Reference

Operational checklist execution, register balancing, and food safety compliance for store s07 across the 2026-08-01 to 2026-08-07 operating window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning preparation sequence beginning at 05:30 (`shift_templates`), verifying equipment readiness and cold holding temperatures. |
| Grinder Calibration | Espresso grinder dial-in routine tracked in `grinder_calibrations`, evaluated prior to opening service. |
| Z-Report | Final register settlement summary generated per terminal session, stored in `pos_s07_z_reports` (12 records logged). |
| Drawer Reconciliation | Cash and tender alignment audit matching `pos_s07_tenders` against drawer closing counts (`cash_drawer_counts`). |
| Sanitation Check | Food-contact surface and station cleaning log recorded under `sanitation_checks` (112 chain-wide records). |

## 2. Settlement and Calibration Formulas

- **Tender Settlement Variance** = `pos_s07_tenders.amount` − `pos_s07_z_reports.total_amount`. Reconciles total tender intake ($4,925.26 across 491 tenders) against registered Z-report totals.
- **Ticket Item Net Margin** = `pos_s07_ticket_items.amount` ($4,723.75 across 1,093 items) − `pos_s07_tickets.amount` ($4,577.00 across 507 tickets). Represents applied discounts and item-level offsets.
- **Grinder Calibration Bound** = Range evaluation on `grinder_calibrations.setting`. Acceptable operating calibration values must fall strictly between 18.0 and 38.0.
- **Per-Ticket Settlement Average** = `pos_s07_tenders.amount` ÷ `COUNT(pos_s07_tenders.id)`. Baseline target evaluates to exactly $10.03 per tender transaction.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 `store_task_templates`; opening and closing validation queries must join to underlying operational logs (`sanitation_checks`, `temperature_readings`, `pos_s07_z_reports`).
- `pos_s07_z_reports` covers 2026-08-01 through 2026-08-06; no end-of-day Z-reports exist for 2026-08-07 as of simulation timestamp 15:30:00.
- Hourly traffic tables `hourly_traffic_s07_wk1` through `hourly_traffic_s07_wk4` contain 0 rows; intra-day labor allocation cannot be measured against sensor traffic for this unit.
- Operating time values are recorded under local timezone `America/Los_Angeles`.