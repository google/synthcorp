# Food Safety Log Reference: Refrigeration & Sanitation Monitoring

Operational monitoring for refrigeration, hot holding, and sanitation spanning 2026-08-01 through 2026-08-04 across 256 `temperature_readings` and 64 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring of milk and perishables logged in `temperature_readings`. |
| Hot Holding | Temperature verification for heated food equipment logged in `temperature_readings`. |
| Out of Range | A temperature observation falling outside mandated cold (≤ 41°F) or hot (≥ 135°F) safe thresholds. |
| Sanitation Check | Scheduled sanitization and surface protocol verified in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`. Network total is 3 incidents: store 3 (1), store 4 (1), and store 7 (1). Store s05 maintains 0 out-of-range events.
- **Sanitation Check Completion** = COUNT(`check_id`) from `sanitation_checks` where status is verified. Exactly 64 completed checks exist system-wide.
- **Refrigeration Safe Limit** = `temperature` ≤ 41.0°F in `temperature_readings`.
- **Hot Holding Safe Limit** = `temperature` ≥ 135.0°F in `temperature_readings`.

## 3. Status and Reading Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation protocol executed and logged; 64 records in `sanitation_checks`. | Yes |
| `IN_RANGE` | Equipment temperature within safe operational limits; 253 readings. | Yes |
| `OUT_OF_RANGE` | Holding failure flagged; 3 readings across stores 3, 4, and 7. | No |

## 4. Reporting Caveats

- Store s05 recorded zero temperature excursions; out-of-range events were isolated to store 3 (1), store 4 (1), and store 7 (1).
- The table `temperature_excursions` contains 0 rows; excursion analytics derive directly from `temperature_readings` and `view_food_safety_log_summary_2026_08_04` (3 rows).
- The 64 completed `sanitation_checks` and 256 `temperature_readings` cover the 4-day window 2026-08-01 through 2026-08-04 exclusively.