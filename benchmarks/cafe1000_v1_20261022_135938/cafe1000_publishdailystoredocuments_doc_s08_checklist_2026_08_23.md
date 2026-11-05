# Store s08 Opening and Closing Checklist Reference

## Business Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record stored in `pos_s08_z_reports` (44 reports, 2026-08-01 to 2026-08-22). |
| Grinder Dial-In | Morning calibration run logged in `grinder_calibrations`; operational grind scale spans 15.0 to 38.0. |
| Drawer Reconciliation | Evening cash verification recorded across `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Check | Food safety and surface cleaning verification logged in `sanitation_checks` (368 chain-wide checks). |

## Operational Metrics & Thresholds

- **Grinder Calibration Range**: `grinder_calibrations.setting` must fall within the range of 15.0 to 38.0.
- **Drawer Settlement Variance**: `register_reconciliations.actual_amount` − `register_reconciliations.expected_amount`; threshold is $0.00.
- **Tender-to-Report Integrity**: `pos_s08_tenders.amount` matched to `pos_s08_z_reports.gross_sales`; s08 tender volume is 1,921 records ($23,358.28 gross).
- **Temperature Compliance**: `temperature_readings.temperature` logged within refrigeration safety limits across the 1,473 reading records.

## Status Encodings

| Stored Value | Meaning | Counts Toward Checklist Completion |
| --- | --- | --- |
| `RECONCILED` | Cash drawer matched expected register closing totals. | Yes |
| `CLOSED` | Shift ended and register session finalized in `register_sessions`. | Yes |
| `PENDING` | Checklist routine open or pending manager sign-off. | No |
| `VARIANCE_FLAG` | Cash drawer discrepancy exceeds $0.00 threshold. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be audited directly against `pos_s08_z_reports`, `sanitation_checks`, and `register_reconciliations`.
- Store s08 generated 44 Z-reports across 22 operational days (2026-08-01 through 2026-08-22), representing exactly two shift settlements per day.
- Total recorded s08 tender amounts ($23,358.28 across 1,921 records) differ from ticket totals ($21,931.04 across 1,988 tickets) due to tips and card processing adjustments.
- Shift assignments operate against `shift_templates` spanning 05:30 opening routines to 13:00 mid-day turnovers.