# Store s01 Opening and Closing Operational Reference

Operational log covering store s01 routines, register balancing, and equipment sanitation between 2026-08-01 and 2026-08-04.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register closure report (`pos_z_reports` / `pos_s01_z_reports`) generated at end-of-day settlement. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at opening and closing sessions. |
| Sanitation Check | Food safety and line hygiene logging stored in `sanitation_checks`. |
| Grinder Calibration | Espresso grind extraction calibration recorded in `grinder_calibrations` (range 18.0 to 38.0). |

## Bespoke Metric Formulas & Thresholds

- **s01 Tender Settlement Total** = SUM(`amount`) from `pos_s01_tenders` across 376 records ($3,942.35 total, average $10.48).
- **s01 Register Variance** = `actual_amount` - `expected_amount` from `register_reconciliations` (72 chain-wide reconciliations logged).
- **Sanitation Routine Target** = COUNT(`sanitation_checks`) = 64 total logged events across the network (16 daily per operating day).
- **Espresso Grinder Setting Threshold** = `calibration_value` in `grinder_calibrations` must sit strictly between 18.0 and 38.0 (64 checks executed).

## Status and Verification Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s01_z_reports` | Verified daily register closeout (9 rows for s01, 2026-08-01 to 2026-08-03). | Yes |
| `cash_drawer_counts` | Opening and shift-end drawer audits (72 system rows). | Yes |
| `sanitation_checks` | Shift cleaning and temperature sanitation logs (64 system rows). | No |
| `temperature_readings` | Refrigeration equipment thermal verification (256 system rows). | No |

## Reporting Caveats

- `pos_s01_z_reports` contains 9 settlement events covering through 2026-08-03; 2026-08-04 mid-day simulation runtime (15:30:00) precedes evening closing reconciliation.
- Store operational checklist tables `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on underlying logs (`pos_s01_z_reports`, `sanitation_checks`, `cash_drawer_counts`).
- Store s01 recorded 389 tickets ($3,714.03 gross ticket revenue) against 376 tender transactions ($3,942.35 gross tenders); voids and tip adjustments account for the variance.
- `store_openings` and `store_closures` tables currently record 0 rows; operational windows are established via `register_sessions` and `shift_assignments`.