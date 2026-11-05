# Store s07 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement report reconciling terminal cash drawers (`pos_s07_z_reports`). |
| Grinder Calibration | Morning opening dial-in routine setting burr grind size (`grinder_calibrations`). |
| Register Reconciliation | Daily settlement audit comparing physical drawer counts to transactions (`register_reconciliations`). |
| Sanitation Check | Food-contact surface and station cleaning routine recorded in `sanitation_checks`. |

## 2. Metrics

- **Average Ticket Amount** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); baseline is $10.66 across 1,599 tickets ($17,037.96 total).
- **Average Item Amount** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); baseline is $4.52 across 3,877 items ($17,521.70 total).
- **Tender-to-Ticket Net Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.amount`); tenders recorded $18,133.52 across 1,541 rows versus $17,037.96 in tickets.
- **Grinder Calibration Setting** = Direct value from `grinder_calibrations.setting`; operational boundaries are 15.0 to 38.0 across 322 calibration events.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on subsystem logs (`sanitation_checks`, `pos_s07_z_reports`).
- Store s07 accumulated exactly 38 `pos_s07_z_reports` between 2026-08-01 and 2026-08-19 (2 shifts closed daily).
- Temperature compliance tracks 1,281 readings in `temperature_readings`; `temperature_excursions` contains 0 rows.
- Water filtration checklist tasks executed exclusively between 2026-08-07 and 2026-08-14 across 32 records in `water_filter_changes`.