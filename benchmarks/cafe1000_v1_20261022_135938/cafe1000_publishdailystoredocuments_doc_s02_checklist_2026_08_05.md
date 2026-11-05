# Store s02 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup logged in `sanitation_checks` and `grinder_calibrations` before the 05:30 shift open. |
| Z-Report | End-of-day register settlement record stored in `pos_s02_z_reports` verifying sales and tenders. |
| Register Session | Terminal cashier shift logged in `register_sessions` and verified against `register_reconciliations`. |
| Sanitation Check | Routine hygiene verification logged in `sanitation_checks` alongside cold storage `temperature_readings`. |

## Bespoke Formulas and Thresholds

- **Tender-to-Sales Discrepancy** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); store baseline across 496 tickets is $4,589.05 − $4,347.40 = +$241.65.
- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is $8.76 for store s02.
- **Grinder Calibration Range** = `grinder_calibrations.calibration_value`; valid operational extraction range is strictly 18.0 to 38.0.
- **Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is 2.11 items per ticket (1,046 items across 496 tickets).

## Reporting Caveats

- Workflow logs in `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on `sanitation_checks` (80 records) and `temperature_readings` (320 records).
- `pos_s02_z_reports` contains 12 settlements covering 2026-08-01 through 2026-08-04; closing settlements for 2026-08-05 remain pending at the 2026-08-05 15:30:00 simulation timestamp.
- Store operational hours and shifts evaluate strictly under `America/Los_Angeles` time; opening shifts start at 05:30 per `shift_templates`.
- Register settlement queries must account for 477 tender events (`pos_s02_tenders`) mapped to 496 tickets (`pos_s02_tickets`), reflecting split tenders and multi-tender transactions.