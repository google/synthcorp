# Store s03 Opening and Closing Checklist Reference

Operational verification rules for Store s03 opening routines, register settlements, and sanitation logs based on data through 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup executed before the 05:30 shift template start, including dial-in and drawer initial count. |
| Z-Report | Final register settlement batch exported to `pos_s03_z_reports` (36 rows recorded between 2026-08-01 and 2026-08-18). |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` at shift open and close. |
| Sanitation Check | Food safety and cleaning verification logged in `sanitation_checks` (304 chain-wide records). |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network average in `int_cash_variances` is -$0.12 across 198 records (total -$23.00).
- **Z-Report Reconciliation Balance** = SUM(`pos_s03_tenders.amount`) − `pos_s03_z_reports.gross_amount`. Store s03 tenders total $16,612.62 across 1,404 transactions.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must remain strictly between 15.0 and 38.0 during morning dial-in.
- **Sanitation Routine Completion Target** = COUNT(`sanitation_checks.check_id`) ≥ 2 per operational day (morning opening and evening closing pass).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `COMPLETED` | Checklist or settlement finalized and verified. | Yes |
| `OPEN` | Shift or register session active; pending closing count. | No |
| `VARIANCE` | Reconciliation variance flagged for manager sign-off. | Yes |
| `HOLD` | Sanitation or equipment check failed tolerance limit. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must join directly to `pos_s03_z_reports`, `cash_drawer_counts`, and `sanitation_checks`.
- Store s03 logged exactly 36 Z-reports across the 18-day active period (2026-08-01 to 2026-08-18), reflecting exactly two register settlements per day.
- Shift handover routines occur between the morning template (05:30 start) and afternoon shift template (13:00 start).
- For Store s03, gross ticket sales in `pos_s03_tickets` ($15,638.84 from 1,456 tickets) differ from `pos_s03_tenders` ($16,612.62) due to modifier charges and payment adjustments.