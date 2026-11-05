# Store s08 Food Safety Log Summary

Operational window: 2026-08-01 to 2026-08-06 across all active store locations.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration unit monitoring requiring temperatures <= 40.0°F. |
| Hot Holding | Warming equipment monitoring requiring holding temperatures >= 140.0°F. |
| Out-of-Range | A reading violating cold or hot holding equipment thresholds. |
| Sanitation Check | Scheduled hygiene and safety task logged in `sanitation_checks`. |

## Metric Formulas and Incident Counts

- **Cold Holding Violation** = `temperature_readings.reading_value > 40.0` for cold storage units.
- **Hot Holding Violation** = `temperature_readings.reading_value < 140.0` for hot holding stations.
- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `is_out_of_range = TRUE`:
  - Store 3 (`store_id = 3`): 1 out-of-range reading.
  - Store 7 (`store_id = 7`): 1 out-of-range reading.
  - Store 8 (`store_id = 8`): 1 out-of-range reading.
- **Sanitation Log Volume** = `COUNT(check_id)` in `sanitation_checks` = 96 completed checks.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Temperature or sanitation check meets target standard. | Yes |
| `FAIL` | Out-of-range temperature or failed sanitation inspection. | No |
| `COMPLETED` | Task executed and recorded in `sanitation_checks`. | Yes |

## Reporting Caveats

- Out-of-range events are isolated single occurrences (`out_of_range_count = 1`) at stores 3, 7, and 8.
- The `temperature_readings` table contains exactly 384 rows spanning 2026-08-01 through 2026-08-06.
- The `sanitation_checks` table contains exactly 96 rows across the 6-day monitoring window.
- Historical daily summaries are partitioned across views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_06`.