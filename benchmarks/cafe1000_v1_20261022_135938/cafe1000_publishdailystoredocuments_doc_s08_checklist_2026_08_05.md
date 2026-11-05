# Store s08 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Morning prep commencing at 05:30 shift template time covering equipment calibration and station verification. |
| Z-Report | Final register closing audit record logged in `pos_s08_z_reports`. |
| Register Reconciliation | End-of-day tender balancing comparing cash drawer counts to settled receipts. |
| Sanitation Routine | Health and hygiene inspection logs recorded in `sanitation_checks`. |

## Metrics and Thresholds

- **Ticket Gross Total** = SUM(`pos_s08_tickets.total_amount`); Store s08 baseline is $3,061.22 across 334 tickets (average ticket $9.17).
- **Item Sales Value** = SUM(`pos_s08_ticket_items.price`); Store s08 baseline is $3,170.00 across 740 items (average item $4.28).
- **Tender Settlement Total** = SUM(`pos_s08_tenders.amount`); Store s08 baseline is $3,241.21 across 322 tenders (average $10.07).
- **Grinder Calibration Range** = Dial setting in `grinder_calibrations.setting_value`; acceptable bounds are 18.0 to 38.0.
- **Sanitation Inspection Count** = COUNT(`sanitation_checks.id`); network volume baseline is 80 checks between 2026-08-01 and 2026-08-05.

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be queried through proxy tables `sanitation_checks` (80 rows) and `temperature_readings` (320 rows).
- Store s08 operates in `America/Los_Angeles`; checklist verification must align against the 05:30 opening shift template.
- Z-report settlements for Store s08 (`pos_s08_z_reports`) cover 8 records dated 2026-08-01 through 2026-08-04.
- As of simulation timestamp 2026-08-05 15:30:00, closing settlements for 2026-08-05 are incomplete in `pos_s08_z_reports`.