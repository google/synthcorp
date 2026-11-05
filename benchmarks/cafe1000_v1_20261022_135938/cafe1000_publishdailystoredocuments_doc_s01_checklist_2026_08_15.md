# Store s01 Opening and Closing Checklist Reference

Operational checklist execution and register settlement standards for Store s01 covering the active operational window (2026-08-01 to 2026-08-15).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Espresso calibration procedure logging coarse/fine grind settings in `grinder_calibrations` (range 16.0–38.0). |
| Register Session | Active cash register terminal session logged in `register_sessions` (270 network rows). |
| Z-Report | POS end-of-day reconciliation export stored in `pos_s01_z_reports` (42 rows, 2026-08-01 to 2026-08-14). |
| Sanitation Check | Food safety and hygiene log logged in `sanitation_checks` (240 network rows). |

## Bespoke Metric Formulas and Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` read from `int_cash_variances`; network accumulated $-15.00 across 126 records (mean $-0.12).
- **Z-Report Reconciliation Variance** = SUM(`tender_amount`) in `pos_s01_tenders` − SUM(`gross_amount`) in `pos_s01_z_reports` per terminal business date.
- **Dial-in Target Range** = calibration setting in `grinder_calibrations` must sit within [16.0, 38.0] before opening shift launch at 05:30.
- **Cold Holding Safety** = storage temperature in `temperature_readings` (960 records); excursions above threshold require immediate corrective action before opening.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Register release complete; cash drawer and tender summary cleared | Yes |
| `ACTIVE` | Register session or task currently open on terminal | No |
| `VOID` | Voided POS transaction line item (`receipt_voids`, 225 rows) | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task verification queries must join directly to `sanitation_checks` and `pos_s01_z_reports`.
- Store s01 opening shifts begin at 05:30 based on `shift_templates`; transactions or calibration readings prior to 05:30 represent pre-opening tests.
- `pos_s01_tickets` records 1,795 transactions ($18,738.74) settled against 1,743 tenders in `pos_s01_tenders` ($20,033.52) across 42 Z-reports.
- Food safety log summaries for Store s01 contain 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15; queries tracking daily sanitation must handle null dates.