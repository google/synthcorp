# Store s02 Opening and Closing Operational Reference

Operational baseline for Store s02 covering daily opening routines, register reconciliations, and sanitation checklists from 2026-08-01 through 2026-08-10 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s02_z_reports`; exactly 27 reports filed across 9 closed days. |
| Cash Variance | Discrepancy between counted drawer cash and POS expected cash, audited in `int_cash_variances`. |
| Grinder Calibration | Morning dial-in grind size and extraction setting recorded in `grinder_calibrations` (valid range 16.0–38.0). |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (160 rows enterprise-wide). |

## 2. Metrics and Formulas

- **Register Settlement Variance** = SUM(`amount`) from `pos_s02_tenders` − SUM(`gross_sales`) from `pos_s02_z_reports`. Store s02 accumulated 1,081 tenders ($11,329.02 gross amount) against 27 Z-reports.
- **Cash Discrepancy Rate** = SUM(`variance_amount`) from `int_cash_variances`; network-wide variance stands at -$3.00 across 36 logged discrepancies (average -$0.08).
- **Grinder Calibration Threshold** = `calibration_value` in `grinder_calibrations`; must evaluate between 16.0 and 38.0 (162 total calibration records).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; Store s02 average ticket is $9.50 across 1,129 tickets ($10,724.75 total).

## 3. Settlement and Task Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `RECONCILED` | Drawer count verified against Z-report with zero unexplained delta. | Yes |
| `VARIANCE_FLAG` | Drawer variance recorded in `int_cash_variances`; requires shift supervisor audit. | Yes |
| `PENDING_CLOSE` | Shift open in `register_sessions`; closing count has not run. | No |
| `INCOMPLETE` | Sanitation check scheduled but missing log in `sanitation_checks`. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be queried directly from `sanitation_checks` and `register_reconciliations` (180 total records).
- `pos_s02_z_reports` ends at 2026-08-09 (27 reports); 2026-08-10 closing settlements are unposted as of the 15:30:00 simulation timestamp.
- Sanitation checklist reporting displays 0 rows in `view_food_safety_log_summary_2026_08_07`; do not interpret missing snapshot rows as store non-compliance.
- Single network health inspection logged on 2026-08-10 10:00:00 generated 3 findings in `inspection_findings`.