# Store s01 Food Safety Log Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration storage monitored via `temperature_readings` (target ≤ 41°F). |
| Hot Holding | Heated unit holding monitored via `temperature_readings` (target ≥ 135°F). |
| Temperature Excursion | Any recorded reading where temperature falls outside safe boundaries. |
| Sanitation Check | Station cleanliness and chemical concentration log in `sanitation_checks`. |

## Metrics and Thresholds

- **Out-of-Range Readings** = `COUNT(reading_id)` WHERE `is_out_of_range = TRUE` in `temperature_readings`. Evaluates to 1 reading for `store_id = 1` and 1 reading for `store_id = 8`.
- **Refrigeration Safety Limit** = `temperature_readings.reading_value` ≤ 41.0°F. Values > 41.0°F flag out-of-range status.
- **Hot Holding Safety Limit** = `temperature_readings.reading_value` ≥ 135.0°F. Values < 135.0°F flag out-of-range status.
- **Sanitation Compliance Count** = `COUNT(check_id)` in `sanitation_checks` where status is verified; total volume across all units is 128 records.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Reading within safe threshold (refrigeration ≤ 41°F, hot holding ≥ 135°F). | Yes |
| `FAIL` | Reading out of range; requires corrective action. | No |
| `COMPLETED` | Sanitation inspection executed and signed off. | Yes |
| `MISSED` | Scheduled log window elapsed without entry. | No |

## Reporting Caveats

- System-wide `temperature_readings` totals 512 rows between 2026-08-01 and 2026-08-08; out-of-range instances are isolated to `store_id = 1` (count = 1) and `store_id = 8` (count = 1).
- Dedicated table `temperature_excursions` contains 0 rows; out-of-range events must be queried directly from `temperature_readings`.
- `sanitation_checks` contains exactly 128 completed records spanning 2026-08-01 through 2026-08-08.
- Aggregated view `view_food_safety_log_summary_2026_08_07` contains 0 rows; analysts querying 2026-08-07 must pull directly from base tables `temperature_readings` and `sanitation_checks`.