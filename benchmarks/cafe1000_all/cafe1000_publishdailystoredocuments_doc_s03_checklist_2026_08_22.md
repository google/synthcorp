# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, settlement verifications, and sanitation standards for Store s03 within the `America/Los_Angeles` timezone.

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final POS register reconciliation record in `pos_s03_z_reports` generated at close. |
| Drawer Count | Opening/closing cash verification row in `cash_drawer_counts` (396 network rows). |
| Dial-In | Grinder setting recorded in `grinder_calibrations` to ensure extraction standards. |
| Sanitation Check | Food safety and surface hygiene log stored in `sanitation_checks` (352 network rows). |

## 2. Settlement & Verification Metrics

- **Register Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Network aggregate logged in `int_cash_variances` is -$18.00 across 252 rows (average -$0.07).
- **Store s03 Tender Capture Rate** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.total_amount`). For s03: $19,975.84 tenders across 1,640 records against $18,841.89 ticket gross across 1,704 records.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must remain between 15.0 and 38.0 during morning opening routine (354 records logged).
- **Z-Report Daily Cadence** = 2 reports per day per store. Store s03 completed 42 Z-reports across the 21-day window (2026-08-01 to 2026-08-21).

## 3. Operational Status Encodings

| Stored value | Meaning | Included in Settlement |
| --- | --- | --- |
| `OPEN` | Shift started; opening tasks complete; shift templates begin at 05:30. | No |
| `CLOSED` | Shift ended; closing tasks and drawer counts complete; template ends 13:00+. | Pending |
| `RECONCILED` | `register_reconciliations` matches `pos_s03_z_reports` batch total. | Yes |
| `VARIANCE_FLAG` | Cash discrepancy detected and logged to `int_cash_variances`. | Yes (net of variance) |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist audit queries must join `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- Store s03 operating window in `pos_s03_z_reports` spans 2026-08-01 through 2026-08-21; transactions past this period up to timestamp 2026-08-22 15:30:00 remain unclosed.
- Card settlement verification relies on `cardproc_batches` (176 rows, $196,706.15 total across all stores) and cannot be verified via raw POS tenders alone.