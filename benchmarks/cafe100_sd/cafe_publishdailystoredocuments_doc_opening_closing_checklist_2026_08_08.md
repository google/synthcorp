# Opening and Closing Checklist — 2026-08-08 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | A single shift window in `register_sessions` (16 total rows, 2026-08-01 to 2026-08-08) across 2 `registers`. |
| Drawer Reconciliation | End-of-shift verification matching `cash_drawer_counts` (16 rows) to `register_reconciliations` (16 rows). |
| Cooling Log | Temperature verification in `temperature_readings` (64 total rows) across 4 monitored refrigeration units out of 15 `equipment` items. |
| Sanitation Sign-off | Station cleanliness audit in `sanitation_checks` (16 rows, 2026-08-01 to 2026-08-08). |

## 2. Metrics & Thresholds

- **Cash Over/Short** = `cash_counted` − `cash_expected`. For `business_date = '2026-08-08'`, Register 1 (`opened_by_employee_id = 13`) logged `236.65 - 237.65 = -1.0`, and Register 2 (`opened_by_employee_id = 6`) logged `275.76 - 274.76 = 1.0`. Net store variance is `0.00`.
- **Thermal Compliance** = `temperature_f` ≤ `40.0` sets `within_range = 1`. On 2026-08-08 (14:08:29 to 14:56:08), all 8 readings (`reading_id` 57 to 64) across `equipment_id` 7, 8, 9, and 10 recorded between `36.5` and `40.0` (`within_range = 1`).
- **Sanitation Pass Rate** = `passed_sanitation_checks` ÷ (`passed_sanitation_checks` + `failed_sanitation_checks`). All 2026-08-08 sign-offs recorded `2` passed and `0` failed.

## 3. Register & Equipment Encodings

| Stored Value | Entity / Meaning | Counts in Closing Sign-off |
| --- | --- | --- |
| `register_id = 1` | Primary POS (`opened_at` 05:30:00, `closed_at` 14:00:00, `cash_expected` $237.65) | Yes |
| `register_id = 2` | Secondary POS (`opened_at` 05:30:00, `closed_at` 14:00:00, `cash_expected` $274.76) | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 57 at 37.5°F, `64` at 36.5°F) | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 59 at 40.0°F, `62` at 38.5°F) | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 58 at 36.5°F, `60` at 37.0°F) | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 61 at 38.0°F, `63` at 38.0°F) | Yes |
| `within_range = 1` | Temperature compliant (`36.5`°F to `40.0`°F observed) | Yes |

## 4. Reporting Caveats

- Register sessions close at `14:00:00`, whereas closing temperature readings (`reading_id` 57–64) are captured post-close between `14:08:29` and `14:56:08` prior to the `15:30:00` checklist publication.
- Joining `temperature_readings` to `sanitation_checks` by `equipment_id` and `business_date` fans out temperature rows because each unit logs two afternoon readings (`reading_id` pairs 57/64, 59/62, 58/60, 61/63) against `2` daily `passed_sanitation_checks`.