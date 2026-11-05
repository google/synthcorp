# Opening and Closing Checklist — 2026-08-05 (15:30:00)

Operational Window: 2026-08-01 to 2026-08-05. Active registers: 2 (`register_sessions`: 10 rows; `register_reconciliations`: 10 rows; `cash_drawer_counts`: 10 rows). Equipment inventory: 15 rows (`temperature_readings`: 40 rows; `sanitation_checks`: 10 rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row bounded by `opened_at` and `closed_at` for a given `business_date`. |
| Over/Short | Cash variance (`over_short`) between `cash_counted` and `cash_expected` in `register_reconciliations`. |
| Cold-Holding Reading | Post-close temperature check in `temperature_readings` (`reading_id` 33–40 on 2026-08-05). |
| Sanitation Sign-Off | Shift verification in `sanitation_checks` tallied as `passed_sanitation_checks` and `failed_sanitation_checks`. |

## 2. Metrics & Thresholds

- **Cash Drawer Variance** = `cash_counted` − `cash_expected` = `over_short`. On 2026-08-05, `register_id` 1 (`opened_by_employee_id` 6) recorded `176.72 − 175.72 = 1.0`, and `register_id` 2 (`opened_by_employee_id` 13) recorded `196.56 − 195.56 = 1.0`.
- **Standard Shift Duration** = `closed_at` (`14:00:00`) − `opened_at` (`05:30:00`) = 8.5 hours across both registers.
- **Cold-Holding Range** = `temperature_f` between `35.0` and `38.5` sets `within_range = 1` across all 8 readings on 2026-08-05 (`reading_id` 33–40, logged `14:14:52` to `14:58:21`).
- **Daily Sanitation Quota** = 2 checks per business date (`passed_sanitation_checks = 2`, `failed_sanitation_checks = 0` on 2026-08-05; 10 rows total over 5 days).

## 3. Equipment & Status Encodings

| Stored Value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within target band (35.0°F–38.5°F observed). | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 34: 38.5°F, `reading_id` 39: 37.5°F). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 36: 37.5°F, `reading_id` 37: 38.0°F). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 38: 37.5°F, `reading_id` 40: 35.0°F). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 33: 38.5°F, `reading_id` 35: 37.0°F). | Yes |

## 4. Reporting Caveats

- Closing temperature readings (`reading_ts` `14:14:52` to `14:58:21`) occur after `closed_at` (`14:00:00`); join to sessions by `DATE(reading_ts) = business_date`, not timestamp containment.
- Only 4 of 15 `equipment` rows (`equipment_id` 7, 8, 9, 10) record `temperature_readings` (8 readings/day, 40 total).
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are store-level daily totals repeated across each equipment reading row; do not sum them across `reading_id`.