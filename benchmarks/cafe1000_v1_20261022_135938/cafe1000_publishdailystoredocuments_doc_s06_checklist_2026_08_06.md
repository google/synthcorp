# Store s06 Opening and Closing Checklist Reference

Operational rules for Store s06 opening tasks, register settlement verification, and sanitation routines as of 2026-08-06 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s06_z_reports` totaling tender receipts. |
| Grinder Calibration | Opening burr alignment check stored in `grinder_calibrations` (range 18.0 to 38.0). |
| Sanitation Check | Food-contact surface and station cleaning log in `sanitation_checks`. |
| Drawer Reconciliation | Verifying physical counted currency in `cash_drawer_counts` against `register_reconciliations`. |

## 2. Settlement & Operational Metrics

- **Register Settlement Variance** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`register_reconciliations.expected_amount`). Threshold must equal $0.00 prior to session close.
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`. Acceptable opening bounds are 18.0 to 38.0.
- **Average Ticket Value** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.id`). S06 benchmark is $8.99 ($3,597.09 across 400 tickets).
- **Tender Settlement Ratio** = COUNT(`pos_s06_tenders.id`) ÷ COUNT(`pos_s06_tickets.id`). S06 baseline is 0.9575 (383 tenders across 400 tickets).

## 3. Shift and Execution Encodings

| Stored value | Meaning | Counts toward audit |
| --- | --- | --- |
| `05:30` | Earliest shift opening template in `shift_templates`; triggers opening logs. | Yes |
| `13:00` | Latest shift handover template in `shift_templates`; marks closing cycle. | Yes |
| `America/Los_Angeles` | Base timezone stored for Store s06 operating hours and punch timestamps. | Yes |
| `OPEN` | Active register session in `register_sessions` prior to final Z-report. | No |

## 4. Reporting Caveats

- Store s06 recorded 10 rows in `pos_s06_z_reports` from 2026-08-01 to 2026-08-05; closing reports for 2026-08-06 post after the 15:30:00 simulation timestamp.
- Tables `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on `sanitation_checks` (96 rows network-wide) and `pos_s06_z_reports`.
- Tender total ($3,798.26 across 383 records) exceeds ticket total ($3,597.09 across 400 records) due to post-ticket card tips and multi-tender splits.
- Network equipment monitoring contains 96 grinder calibrations and 384 temperature readings spanning 2026-08-01 to 2026-08-06.