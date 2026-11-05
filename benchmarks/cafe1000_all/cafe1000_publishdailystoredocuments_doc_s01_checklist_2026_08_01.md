# Store s01 Opening and Closing Checklist Reference

Operational checklist execution, register balancing, and food safety routines for store s01 and network stores on 2026-08-01 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Store open verification covering early shift assignment (earliest 05:30), grinder calibration, and initial drawer balance. |
| Register Session | Active POS register shift in `register_sessions` paired 1:1 with `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning audit logged in `sanitation_checks` alongside refrigeration `temperature_readings`. |
| Register Settlement | End-of-day register balancing matching `receipt_payments` against counted cash and card batch settlements. |

## Bespoke Metric Formulas and Thresholds

- **Grinder Calibration Tolerance** = Setting in `grinder_calibrations`; must sit between 20.0 and 35.0 during morning setup.
- **Drawer Reconciliation Variance** = `cash_drawer_counts.closing_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00 variance before closing sign-off.
- **Card Batch Settlement Amount** = SUM(`card_settlements.amount`); matches processed register card payments ($161.71 across 8 settlement batches).
- **Food Safety Audit Total** = COUNT(`sanitation_checks`) + COUNT(`temperature_readings`); daily chain baseline requires 16 sanitation logs and 64 temperature logs.

## Reporting Caveats

- Workflow tables `store_tasks` and `store_task_completions` contain 0 rows; checklist verification must be queried directly from `sanitation_checks` (16 rows) and `grinder_calibrations` (16 rows).
- Operational records for 2026-08-01 are finalized through simulation timestamp 2026-08-01 15:30:00; mid-day closing checks reflect 18 `register_sessions` and 18 `register_reconciliations`.
- Evening register reconciliation must account for 16 `receipt_voids` prior to validating the 761 `receipt_payments` ($7,854.30 gross).
- Operational food safety status is aggregated under `view_food_safety_log_summary_2026_08_01` (2 rows) rather than task execution tables.