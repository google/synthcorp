# Opening and Closing Checklist Reference (`2026-08-07 15:30:00`)

Operational window `2026-08-01` to `2026-08-07`: 2 `registers`, 14 `register_sessions`, 14 `cash_drawer_counts`, 14 `register_reconciliations`, 15 `equipment` units, 56 `temperature_readings`, and 14 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row bounded by `opened_at` (`05:30:00`) and `closed_at` (`14:00:00`). |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` and `register_reconciliations` by `register_id` and `business_date`. |
| Closing Cooling Log | Post-close `temperature_readings` (`reading_ts` > `14:00:00`) across 4 refrigeration units (`equipment_id` IN (7, 8, 9, 10)). |
| Station Sign-off | Daily `sanitation_checks` rows (2 checks per business day across the 7-day window; 14 rows total). |

## 2. Metrics & Thresholds

- **Register Over/Short** = `cash_counted` - `cash_expected`. On `2026-08-07`, `register_id = 1` (opened by `opened_by_employee_id = 13`) posted `177.04 - 177.54 = -0.50`; `register_id = 2` (opened by `opened_by_employee_id = 6`) posted `343.01 - 341.51 = 1.50`.
- **Net Daily Cash Variance** = `SUM(over_short)` grouped by `business_date`. For `2026-08-07`, net variance is `1.00` (`520.05` counted vs. `519.05` expected).
- **Refrigeration Compliance** = `temperature_f` between `37.0` and `38.5` evaluates to `within_range = 1` across all 8 closing readings (`reading_id` 49 through 56).
- **Daily Sanitation Pass Rate** = `passed_sanitation_checks` ÷ (`passed_sanitation_checks` + `failed_sanitation_checks`). For `2026-08-07`, `2 ÷ (2 + 0) = 1.00`.

## 3. Equipment & Compliance Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | Temperature reading within safe cooling threshold (`37.0`–`38.5` °F). | Yes |
| `within_range = 0` | Out-of-range temperature reading (0 instances on `2026-08-07`). | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 50, 53). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 54, 56). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 49, 51). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 52, 55). | Yes |

## 4. Reporting Caveats

- **Sanitation Join Grain**: `passed_sanitation_checks` (`2`) and `failed_sanitation_checks` (`0`) are daily store-wide totals joined onto each of the 8 `temperature_readings` rows; do not sum them across `reading_id` or you will overstate checks by 8x (16 instead of 2).
- **Double Verification**: Each of the 4 refrigeration units logs exactly 2 closing readings between `14:05:26` and `14:59:14` on `2026-08-07`.
- **Active Equipment Scope**: Only 4 of the 15 rows in `equipment` participate in closing temperature logs.