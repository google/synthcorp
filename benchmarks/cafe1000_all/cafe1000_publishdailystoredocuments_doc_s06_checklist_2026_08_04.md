# Store s06 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement summary in `pos_s06_z_reports` (6 records, 2026-08-01 to 2026-08-03). |
| Grinder Calibration | Morning dialing routine in `grinder_calibrations`; calibrated setting spans 18.0 to 38.0 across 64 chain records. |
| Sanitation Check | Food-contact inspection record in `sanitation_checks` (64 records between 2026-08-01 and 2026-08-04). |
| Drawer Count | Cash drawer opening and closing verification logged in `cash_drawer_counts` (72 chain records). |

## 2. Metric Formulas and Thresholds

- **Register Settlement Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_z_reports.amount`). Store s06 baseline tender volume is $2,215.31 across 232 records.
- **Item Price Average** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.line_id`). Evaluates to $4.26 against 513 items totaling $2,184.75.
- **Average Ticket Gross** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 benchmark is $8.59 across 245 tickets ($2,104.96 gross revenue).
- **Dialing Range Tolerance** = `grinder_calibrations.setting`; valid operational range is constrained to 18.0 through 38.0.

## 3. Status and Operational Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `05:30` | Earliest opening shift template start time in `shift_templates`. | Yes |
| `13:00` | Latest mid-day transition shift template start time in `shift_templates`. | Yes |
| `CLOSED` | Settled register session status in `register_sessions` (72 records chain-wide). | Yes |
| `TEMPLATE` | Available checklist definitions in `store_task_templates` (12 rows). | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be reconstructed from `sanitation_checks` (64 rows), `temperature_readings` (256 rows), and `grinder_calibrations` (64 rows).
- Store s06 Z-reports terminate on 2026-08-03 (6 rows); transactions from 2026-08-04 prior to simulation timestamp 15:30:00 lack settled Z-reports.
- Tender collections ($2,215.31 from 232 records) exceed net ticket value ($2,104.96 from 245 records) due to partial tenders and discounts.
- Shift execution spans 240 `time_punches` against 181 `sched_shifts`, while `sched_shift_swaps` contains 0 rows.