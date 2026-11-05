# Store s02 Opening and Closing Checklist: Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day settlement batch balancing tenders against closed receipts (`pos_s02_z_reports`). |
| Dial-In | Opening calibration routine for espresso grinders logged in `grinder_calibrations` (range 16.0 to 38.0). |
| Drawer Reconciliation | Cash drawer count balanced against expected register totals in `register_reconciliations`. |
| Sanitation Check | Daily facility and station cleanliness log recorded in `sanitation_checks`. |

## Metrics and Thresholds

- **Z-Report Settlement Gross** = SUM(`pos_s02_tenders.amount`) matched to `pos_s02_z_reports`; Store s02 totaled $18,967.70 across 1,686 tenders across 42 Z-reports.
- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); Store s02 baseline is $10.21 ($17,944.55 total across 1,757 tickets).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting`; valid opening calibration range is 16.0 to 38.0 across 242 network records.
- **Cash Drawer Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; tracked in `int_cash_variances` (126 records, total -$15.00, average -$0.12).

## Reporting Caveats

- All operational timestamps for Store s02 reside in the `America/Los_Angeles` timezone.
- Opening shifts begin at 05:30 per `shift_templates`; closing handovers align with the 13:00 template transition.
- `pos_s02_z_reports` contains 42 reconciliation runs spanning 2026-08-01 through 2026-08-14.
- Tables `store_tasks` and `store_task_completions` hold 0 rows; opening and closing verification relies on `sanitation_checks` (240 rows), `temperature_readings` (960 rows), and `grinder_calibrations` (242 rows).