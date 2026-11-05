# Opening and Closing Checklist — Reference Note (2026-08-11 15:30:00)

Operational window 2026-08-01 to 2026-08-11: 2 `registers`, 22 `register_sessions`, 22 `cash_drawer_counts`, 22 `register_reconciliations`, 88 `temperature_readings`, and 22 `sanitation_checks` across 15 `equipment` units.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row per register (`register_id` 1 or 2) per `business_date`, opened at `05:30:00` and closed at `14:00:00`. |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` and `register_reconciliations` comparing `cash_counted` against `cash_expected`. |
| Closing Cooling Log | Post-close `temperature_readings` taken between `14:00:00` and `15:30:00` across 4 refrigeration units (`equipment_id` 7, 8, 9, 10). |
| Station Sign-off | Daily `sanitation_checks` rows (2 per business date) linked to closing equipment verification. |

## 2. Metrics and Formulas

- **Drawer Over/Short** = `cash_counted - cash_expected` (stored in `over_short`). On `2026-08-11`, Register 1 (`opened_by_employee_id = 13`) recorded `245.54 - 244.04 = 1.5`, and Register 2 (`opened_by_employee_id = 6`) recorded `281.84 - 280.34 = 1.5`.
- **Daily Combined Cash Counted** = `SUM(cash_counted)` across both registers (`527.38` vs `524.38` expected on `2026-08-11`, net `over_short` = `3.00`).
- **Cooling Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. On `2026-08-11` (`reading_id` 81 to 88), 8 of 8 readings (`36.0`°F to `38.0`°F) had `within_range = 1` (100%).
- **Daily Sanitation Pass Count** = `passed_sanitation_checks` minus `failed_sanitation_checks` per `business_date` (`2` passed, `0` failed on `2026-08-11`).

## 3. Equipment and Check Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | Temperature reading between `36.0`°F and `38.0`°F (`reading_id` 81–88 on `2026-08-11`). | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`36.0`°F at `14:33:55`, `37.0`°F at `14:44:51`). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`37.5`°F at `14:36:26`, `38.0`°F at `14:55:04`). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`37.5`°F at `14:03:41`, `37.0`°F at `14:22:54`). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`37.0`°F at `14:13:32`, `37.0`°F at `14:47:41`). | Yes |

## 4. Reporting Caveats

- `passed_sanitation_checks` (`2`) and `failed_sanitation_checks` (`0`) are store-wide daily totals joined onto each equipment reading row; summing them across the 8 daily `temperature_readings` rows inflates sanitation check counts 8x.
- Closing `temperature_readings` (`14:03:41` to `14:55:04`) occur after `register_sessions.closed_at` (`14:00:00`) but before checklist publication (`15:30:00`).
- Only 4 of the 15 rows in `equipment` (`equipment_id` 7, 8, 9, 10) record `temperature_readings` (2 readings per unit per day, 88 total over 11 days).