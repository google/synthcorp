# Store s08 Checklist and Settlement Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s08_z_reports` (4 rows, 2026-08-01 to 2026-08-02). |
| Tender | Settlement payment record in `pos_s08_tenders` (157 rows, grossing $1,617.01). |
| Calibration | Morning opening grinder dial recorded in `grinder_calibrations` (range 18.0 to 35.0). |
| Sanitation Routine | Documented cleaning check stored in `sanitation_checks` (48 rows across the store network). |

## Bespoke Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s08_tickets.amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`) = $1,553.07 ÷ 163 = $9.53.
- **Average Tender Settlement** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`) = $1,617.01 ÷ 157 = $10.30.
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.line_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`) = 372 ÷ 163 = 2.28 items/ticket (gross amount $1,598.00).
- **Grinder Calibration Range** = Setting value recorded in `grinder_calibrations`; minimum valid reading is 18.0 and maximum is 35.0.

## Reporting Caveats

- `store_tasks`, `store_task_completions`, and `store_hours` contain 0 rows; opening and closing verification relies directly on `sanitation_checks` (48 rows) and `pos_s08_z_reports` (4 rows).
- POS Z-reports for store s08 (`pos_s08_z_reports`) cover only 2026-08-01 through 2026-08-02, whereas enterprise `register_sessions` (54 rows) and `sanitation_checks` extend through 2026-08-03.
- Store s08 tender totals ($1,617.01 over 157 transactions) exceed ticket totals ($1,553.07 over 163 tickets) due to tip inclusions and multi-tender splits.
- All operating hours align with the `America/Los_Angeles` timezone, where the earliest opening shift starts at 05:30 based on `shift_templates`.