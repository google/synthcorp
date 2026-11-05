# Store s04 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store s04 across 2026-08-01 and 2026-08-02.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification including grinder calibration, sanitation sign-off, and opening cash drawer setup. |
| Z-Report | Final register daily close reading (`pos_z_reports`, `pos_s04_z_reports`); locks daily tender balancing. |
| Sanitation Check | Food safety and surface cleaning logs stored in `sanitation_checks` (32 chain-wide rows). |
| Cash Reconciliation | Comparison of physical count (`cash_drawer_counts`) to session sales in `register_reconciliations`. |

## 2. Metrics & Operational Formulas

- **Store s04 Ticket Average**: SUM(`pos_s04_tickets.total`) / COUNT(`pos_s04_tickets.ticket_id`) = $914.29 / 86 = $10.63.
- **Store s04 Tender Variance**: SUM(`pos_s04_tenders.amount`) - SUM(`pos_s04_tickets.total`) = $966.53 (79 records) - $914.29 (86 records) = +$52.24 overage/tip adjustment.
- **Store s04 Item Average**: SUM(`pos_s04_ticket_items.price`) / COUNT(`pos_s04_ticket_items.item_id`) = $940.75 / 219 items = $4.30 per item.
- **Grinder Calibration Threshold**: Setting dial must calibrate between 18.0 and 35.0 (read from `grinder_calibrations`).

## 3. Register & Shift Encodings

| Stored Value | Table / Meaning | Counts in Settlement |
| --- | --- | --- |
| `05:30` | `shift_templates`: Opening morning shift start time | Yes (Labor) |
| `13:00` | `shift_templates`: Afternoon shift handover time | Yes (Labor) |
| `pos_s04_z_reports` | Store s04 daily register settlement reports (2 rows: 2026-08-01) | Yes (Settlement) |
| `sanitation_checks` | Store operational sanitation verification records (32 rows total) | Yes (Compliance) |

## 4. Reporting Caveats

- Store s04 recorded 2 `pos_s04_z_reports` on 2026-08-01 for closing settlement; total network registered 15 `pos_z_reports`.
- Generic task completions (`store_tasks`, `store_task_completions`) have 0 rows; checklist audit queries must join `sanitation_checks`, `grinder_calibrations`, and `pos_s04_z_reports`.
- Store s04 generated 86 tickets and 219 ticket items, but only 79 raw tender rows in `pos_s04_tenders`.
- `temperature_readings` has 128 network rows and `temperature_excursions` has 0 rows for the period.