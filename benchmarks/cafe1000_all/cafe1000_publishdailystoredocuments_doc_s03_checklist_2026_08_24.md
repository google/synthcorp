# Store s03 Opening and Closing Checklist Operational Reference

Operational logging reference for store s03 opening routines, register settlement, and sanitation verification. Current simulation cutoff: 2026-08-24 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-shift register settlement; store s03 logs 46 records in `pos_s03_z_reports` between 2026-08-01 and 2026-08-23. |
| Drawer Reconciliation | Cash drawer count balancing logged in `register_reconciliations` and `cash_drawer_counts`. |
| Sanitation Check | Food-contact surface and station hygiene log in `sanitation_checks` (384 records network-wide). |
| Grinder Calibration | Espresso burr setting recorded in `grinder_calibrations` (valid dial-in range: 15.0 to 38.0). |

## 2. Metric Formulas and Thresholds

- **Cash Over/Short** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network aggregate across 288 `int_cash_variances` records equals -$37.00 (average -$0.13 per drawer).
- **Z-Report Tender Balancing** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_z_reports.gross_amount`). Store s03 logged $22,631.20 across 1,816 tenders vs 46 Z-reports.
- **Grinder Setting Boundary** = Recorded calibration setting in `grinder_calibrations.setting_value`. Values must fall within 15.0 to 38.0; out-of-range dial-in blocks opening sign-off.
- **Drawer Audit Discrepancy** = `register_reconciliations.discrepancy_amount`; must equal $0.00 for clean unassisted closure.

## 3. Routine Verification Encodings

| Stored Status | Meaning | Counts Toward Task Completion |
| --- | --- | --- |
| `VERIFIED` | Register balanced against Z-report with variance within tolerance. | Yes |
| `OVER_SHORT` | Register settled with cash variance logged to `int_cash_variances`. | Yes |
| `CALIBRATED` | Espresso grinder dial-in validated within 15.0–38.0 calibration limits. | Yes |
| `FAILED` | Equipment check, temperature check, or sanitation routine out of compliance. | No |

## 4. Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; task compliance must be derived directly from `sanitation_checks`, `grinder_calibrations`, and `pos_s03_z_reports`.
- Store s03 tender gross ($22,631.20 from 1,816 rows) exceeds ticket gross ($21,362.44 from 1,887 tickets in `pos_s03_tickets`) due to tip collections and multi-tender splits.
- All 46 store s03 Z-reports cover shifts through 2026-08-23; closing checklists for 2026-08-24 are pending the 15:30:00 simulation cutoff.