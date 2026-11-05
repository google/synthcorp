# Store s07 Opening and Closing Checklist Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification logged prior to 05:30 shift templates, covering grinder calibration and refrigeration readings. |
| Z-Report | End-of-day register settlement record in `pos_s07_z_reports` summarizing daily cash and tender totals. |
| Register Session | Cashier terminal operation tracked between opening and closing drawer counts in `register_sessions`. |
| Sanitation Routine | Shift sanitation protocol recorded in `sanitation_checks` covering service areas and line equipment. |

## 2. Metrics and Thresholds

- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`. Valid operating calibration threshold is 18.0 to 38.0.
- **Tender Settlement Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.amount`). Store s07 total tender is $3,340.42 across 327 records versus ticket gross of $3,107.85 across 337 records.
- **Average Item Revenue** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.ticket_item_id`). Baseline is $4.29 across 747 records totaling $3,202.50.
- **Z-Report Settlement Frequency** = COUNT(`pos_s07_z_reports.report_id`) ÷ operating days. Store s07 target is 2 reports per day (8 total records across 2026-08-01 through 2026-08-04).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must reference `sanitation_checks` (80 rows), `temperature_readings` (320 rows), and `grinder_calibrations` (80 rows).
- `pos_s07_z_reports` contains 8 records ending on 2026-08-04; evening register closing for 2026-08-05 has not posted as of simulation timestamp 2026-08-05 15:30:00.
- `pos_s07_tenders` (327 records, average $10.22) does not align 1:1 with `pos_s07_tickets` (337 records, average $9.22); do not join on raw counts assuming identical granularity.
- Chainwide drawer operations comprise 18 active registers across 20 stores, with 90 records each in `cash_drawer_counts` and `register_reconciliations`.