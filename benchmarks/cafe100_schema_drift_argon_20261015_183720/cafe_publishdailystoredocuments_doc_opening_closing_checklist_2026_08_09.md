# Opening and Closing Checklist — 2026-08-09

Published at 2026-08-09 15:30:00. Covers the 2026-08-01 to 2026-08-09 operational window across 2 `registers`, 18 `register_sessions`, 18 `register_reconciliations`, 72 `temperature_readings`, and 18 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions`; spans `opened_at` (05:30:00) to `closed_at` (14:00:00). |
| Cash Reconciliation | Pairing of `cash_drawer_counts` (18 rows) and `register_reconciliations` (18 rows) per `register_id` and `business_date`. |
| Cold-Holding Log | Post-close temperature verification in `temperature_readings` across 4 monitored refrigeration units out of 15 total `equipment` rows. |
| Sanitation Sign-Off | Daily station verification recorded in `sanitation_checks` (18 rows, 2 per day from 2026-08-01 to 2026-08-09). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted` − `cash_expected`. On 2026-08-09, `register_id = 1` (`opened_by_employee_id = 13`) posted $175.59 counted vs. $176.09 expected (`over_short = -0.5`), and `register_id = 2` (`opened_by_employee_id = 6`) posted $205.17 counted vs. $203.17 expected (`over_short = 2.0`).
- **Net Daily Cash Variance** = SUM(`over_short`) WHERE `business_date = '2026-08-09'`, totaling +$1.50 ($380.76 total counted vs. $379.26 total expected).
- **Thermal Compliance Threshold** = `temperature_f` ≤ 40.0°F sets `within_range = 1`. Readings on 2026-08-09 (IDs 65–72) ranged from 35.5°F to 40.0°F; all 8 readings scored `within_range = 1`.

## 3. 2026-08-09 Equipment & Register Log

| Entity ID | Name / Employee | Metric / Window | Stored Status / Value | Counts as Compliant |
| --- | --- | --- | --- | --- |
| `register_id = 1` | `opened_by_employee_id = 13` | 05:30:00–14:00:00 | `over_short = -0.5` | Yes |
| `register_id = 2` | `opened_by_employee_id = 6` | 05:30:00–14:00:00 | `over_short = 2.0` | Yes |
| `equipment_id = 7` | Under-Counter Refrigerator 1 | Readings 70, 68 (`35.5`°F, `38.0`°F) | `within_range = 1` | Yes |
| `equipment_id = 8` | Under-Counter Refrigerator 2 | Readings 67, 65 (`40.0`°F, `40.0`°F) | `within_range = 1` | Yes |
| `equipment_id = 9` | Pastry Display Case | Readings 72, 69 (`35.5`°F, `38.0`°F) | `within_range = 1` | Yes |
| `equipment_id = 10` | Walk-in Refrigerator | Readings 66, 71 (`38.5`°F, `38.5`°F) | `within_range = 1` | Yes |

## 4. Reporting Caveats

- Closing temperature readings (`reading_id` 65 to 72) are logged between 14:05:16 and 14:52:38, after `register_sessions.closed_at` (14:00:00); do not filter equipment logs by register session timestamps.
- `passed_sanitation_checks = 2` and `failed_sanitation_checks = 0` on each temperature row reflect the store's 2 daily `sanitation_checks` rows for `2026-08-09`—joining `temperature_readings` to `sanitation_checks` without deduplicating multiplies check counts by 8.
- Only 4 of the 15 rows in `equipment` (`equipment_id` 7, 8, 9, 10) record thermal readings (`72` total rows across 9 days, 2 readings per unit per day).