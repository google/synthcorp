# Store s07 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store s07 across 2026-08-01 through 2026-08-11.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register batch settlement stored in `pos_s07_z_reports` and `pos_z_reports`. |
| Sanitation Check | Daily sanitation routine log entry recorded in `sanitation_checks` (176 network rows). |
| Cash Reconciliation | Comparison of physical count in `cash_drawer_counts` against expected drawer totals in `register_reconciliations`. |
| Task Completion | Checklist task executed from template stored in `store_task_templates` (12 template rows). |

## 2. Bespoke Metrics & Thresholds

- **Store s07 Net POS Ticket Revenue**: SUM(`pos_s07_tickets.amount`) = $8,419.94 across 847 tickets (average ticket $9.94).
- **Store s07 Tender Verification Total**: SUM(`pos_s07_tenders.amount`) = $9,011.23 across 821 settled records (average $10.98).
- **Cash Variance**: `int_cash_variances.amount` = physical count minus system expected cash; Store s07 operates within system-wide variance of -$20.00 across 54 tracked shifts.
- **Grinder Dial-In Calibration Range**: `grinder_calibrations.setting` must remain strictly between 16.0 and 38.0.
- **Temperature Safe Zone**: `temperature_readings` (704 network readings) must record 0 excursions; excursion count is 0.

## 3. Register Settlement & Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `pos_s07_z_reports` | End-of-day register settlement generated (20 rows, 2026-08-01 to 2026-08-10). | Yes |
| `pos_voids_raw` | Line or ticket voided during shift (146 raw network rows; 166 in `receipt_voids`). | No |
| `refunds` | Processed transaction reversals (16 network rows totaling $72.00). | No |
| `sanitation_checks` | Sanitation routine performed and verified (176 rows). | N/A |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task verification relies on `pos_s07_z_reports`, `sanitation_checks`, and `register_reconciliations`.
- Shift execution spans templates starting between 05:30 (opening) and 13:00 (closing).
- Store s07 register session counts reconcile across exactly 20 distinct Z-reports from 2026-08-01 to 2026-08-10.
- Card processor batch records (`cardproc_batches`) settle independently with 88 total batches system-wide ($86,265.10).