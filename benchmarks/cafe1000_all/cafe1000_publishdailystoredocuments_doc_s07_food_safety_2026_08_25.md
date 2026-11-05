# Store s07 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold storage holding verification in `temperature_readings`. |
| Hot Holding Log | Heated holding equipment monitoring in `temperature_readings`. |
| Sanitation Check | Periodic hygiene and sanitation audits logged in `sanitation_checks`. |
| Excursion | Logged reading violating designated safe temperature thresholds. |

## Metric Formulas and Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` from `temperature_readings`. Network incidents recorded: Store 1 (1), Store 3 (1), Store 6 (1), Store 7 (0).
- **Sanitation Check Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks` (400 total rows).
- **Cold Holding Threshold** = `temperature_readings.temperature` maintained at ≤ 41.0°F (ideal range: 33.0°F–41.0°F).
- **Hot Holding Threshold** = `temperature_readings.temperature` maintained at ≥ 135.0°F.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check fulfilled and logged in `sanitation_checks` (400 rows) | Yes |
| `IN_RANGE` | Temperature reading within critical safety boundary | Yes |
| `OUT_OF_RANGE` | Temperature excursion requiring inspection or action | No |

## Reporting Caveats

- Store s07 registered 0 temperature readings out of range; logged out-of-range occurrences are strictly store 1 (1 count), store 3 (1 count), and store 6 (1 count).
- Physical excursion tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range monitoring relies directly on `temperature_readings` (1,601 total rows).
- Operational records in `sanitation_checks` span from 2026-08-01 through 2026-08-25 across 400 entries.
- Daily aggregate table `ops_mart_food_safety_daily` tracks 153 rows between 2026-08-12 and 2026-08-24.