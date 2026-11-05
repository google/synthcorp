# Store s04 Opening, Settlement, and Sanitation Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s04_z_reports` generated during closing. |
| Drawer Count | Physical cash count stored in `cash_drawer_counts` reconciling session tender to expected cash. |
| Sanitation Check | Hygiene and routine task record logged in `sanitation_checks` during opening and closing shifts. |
| Grinder Dial-in | Espresso calibration reading recorded in `grinder_calibrations` (calibrated between 17.0 and 38.0). |

## Bespoke Metrics and Thresholds

- **Net Register Settlement** = SUM(`pos_s04_tenders.amount`); Store s04 totals $6,079.83 across 572 settled tender rows.
- **Average Ticket Value** = SUM(`pos_s04_tickets.gross_amount`) ÷ COUNT(`ticket_id`); Store s04 baseline is $9.52 ($5,798.54 across 609 tickets).
- **Grinder Calibration Range** = Setting in `grinder_calibrations` must sit within [17.0, 38.0]; values outside this band fail opening verification.
- **Opening Shift Window** = Shift starts evaluated against `shift_templates`, ranging from 05:30 (earliest open) to 13:00 (mid-day handover).

## Status and Verification Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Balanced POS register session with finalized Z-report (14 rows in `pos_s04_z_reports`). | Yes |
| `RECONCILED` | Register drawer variance verified via `register_reconciliations` (144 enterprise rows). | Yes |
| `PASS` | Completed inspection in `sanitation_checks` meeting opening/closing protocol. | Yes |
| `FAIL` | Non-compliant hygiene check requiring manager resolution before trading. | No |

## Reporting Caveats

- Store s04 raw POS tables (`pos_s04_tickets`, `pos_s04_z_reports`) cover 2026-08-01 through 2026-08-07, whereas enterprise logging (`sanitation_checks`, `register_sessions`) extends to 2026-08-08 15:30:00.
- Table `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be queried directly from `sanitation_checks` (128 rows) and `register_reconciliations` (144 rows).
- Equipment preventive maintenance records in `water_filter_changes` (16 total rows) are recorded exclusively on 2026-08-07.
- Store s04 operates in `America/Los_Angeles`; session cutoffs must use local time rather than UTC when joining to `dim_date`.