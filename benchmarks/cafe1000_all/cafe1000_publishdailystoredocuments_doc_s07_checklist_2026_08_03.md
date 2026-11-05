# Store s07 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s07_z_reports` (4 rows, 2026-08-01 to 2026-08-02). |
| Register Session | Operational till window mapped to `register_sessions` (54 total rows across 18 registers). |
| Cash Drawer Count | Physical cash count stored in `cash_drawer_counts` (54 rows) for opening float and closing count. |
| Grinder Calibration | Morning espresso equipment dial-in record in `grinder_calibrations` (48 rows, range 18.0 to 35.0). |
| Sanitation Check | Food safety and cleaning verification log recorded in `sanitation_checks` (48 rows). |

## Bespoke Metrics

- **Tender Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.total_amount`). For store s07, tender volume is $1,709.27 (170 rows) versus $1,596.65 ticket revenue (176 rows), yielding a +$112.62 variance.
- **Drawer Discrepancy** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. Checked at opening and closing across 54 drawer count events.
- **Average Item Revenue** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`). Store s07 realized $1,645.50 across 387 items, averaging $4.25 per item.
- **Dial-in Parameter Compliance** = `grinder_calibrations.setting` bounded between 18.0 (min) and 35.0 (max) during opening station prep.

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing must query `sanitation_checks` (48 rows) and `register_reconciliations` (54 rows) directly rather than task management tables.
- `pos_s07_z_reports` contains 4 closed records ending 2026-08-02, leaving transactions up to simulation timestamp 2026-08-03 15:30:00 unsettled by closing reports.
- `store_hours`, `store_openings`, and `store_closures` tables currently have 0 rows; shift boundaries rely on `shift_templates` (05:30 earliest opening template, 13:00 latest closing template).
- Temperature compliance queries must reference `temperature_readings` (192 rows), as dedicated excursion logs (`temperature_excursions`) contain 0 rows.