# Store s08 Food Safety Log Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Temperature maintenance log for heated food items in `temperature_readings`. |
| Sanitation Check | Periodic sanitization audit logged in `sanitation_checks` (352 total rows). |
| Out of Range | Reading exceeding critical temperature safety boundaries. |

## Bespoke Metric Formulas and Thresholds

- **Refrigeration Compliance**: `temperature_readings.temperature_f` ≤ 41.0°F; readings above 41.0°F flag as out of range.
- **Hot Holding Compliance**: `temperature_readings.temperature_f` ≥ 135.0°F; readings below 135.0°F flag as out of range.
- **Out of Range Count**: SUM(CASE WHEN `is_excursion = 1` THEN 1 ELSE 0 END) from `temperature_readings`. Store 2 has 1 out of range; Store 4 has 1 out of range.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within regulatory limits. | Yes |
| `FAIL` | Out-of-range temperature requiring immediate correction. | No |
| `COMPLETED` | Sanitation audit finished and logged. | Yes |
| `PENDING` | Scheduled sanitation task not yet submitted. | No |

## Reporting Caveats

- Out-of-range logs reflect exactly 1 excursion for `store_id = 2` and 1 excursion for `store_id = 4`; Store s08 (`store_id = 8`) had 0 out-of-range events across the 1,409 total `temperature_readings`.
- Total completed sanitation records stand at 352 rows spanning the operational window 2026-08-01 through 2026-08-22.
- The mart table `ops_mart_food_safety_daily` contains 118 rows and is bounded between 2026-08-12 and 2026-08-21.
- Daily snapshot views `view_food_safety_log_summary_YYYY_MM_DD` report between 0 and 4 summary rows per day across August 2026.