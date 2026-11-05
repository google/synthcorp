# Store Food Safety Log Reference: Temperature & Sanitation Monitoring

System-wide monitoring covers 576 `temperature_readings` and 144 `sanitation_checks` through 2026-08-09 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration check requiring internal unit temps ≤ 40.0°F. |
| Hot Holding | Cooked/held product monitoring requiring equipment temps ≥ 140.0°F. |
| Excursion | A `temperature_readings` record failing mandated holding criteria. |
| Sanitation Check | Scheduled store cleanliness and chemical sanitization task verified in `sanitation_checks`. |

## 2. Metrics and Formulas

- **Out of Range Count** = `COUNT(*)` from `temperature_readings` where values breach thermal boundaries. Observed system exceptions: `store_id = 4` has 1 out-of-range reading; `store_id = 5` has 2 out-of-range readings; Store `s07` has 0.
- **Cold Chain Compliance Rate** = `COUNT(*)` where `degrees_f <= 40.0` ÷ total refrigeration readings in `temperature_readings`.
- **Hot Holding Compliance Rate** = `COUNT(*)` where `degrees_f >= 140.0` ÷ total hot holding readings in `temperature_readings`.
- **Sanitation Completion Count** = `COUNT(*)` logged in `sanitation_checks` (144 completed checks system-wide across all active stores).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `IN_RANGE` | Measured temperature meets safe holding limits. | Yes |
| `OUT_OF_RANGE` | Thermal excursion logged (`store_id = 4`: 1, `store_id = 5`: 2). | No |
| `COMPLETED` | Fully executed and logged check in `sanitation_checks`. | Yes |
| `MISSED` | Mandatory inspection window passed with no entry. | No |

## 4. Reporting Caveats

- Store `s07` maintained full holding compliance across all checks; all 3 system excursions belong exclusively to `store_id` 4 (1) and `store_id` 5 (2).
- View `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries evaluating 2026-08-07 must pull directly from the base `temperature_readings` table.
- Simulation cut-off is 2026-08-09 15:30:00; afternoon and closing sanitation logs for this date are incomplete.
- Unlogged checks represent missed compliance windows rather than null records; join against store operating schedules to calculate completion rates.