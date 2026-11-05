# Store Food Safety Log Reference

Operational date: 2026-08-01. Food safety logs record 64 temperature readings and 16 completed sanitation checks across retail locations.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment storage monitoring targeting holding temperatures ≤ 40.0°F. |
| Hot Holding | Heated display and preparation staging targeting holding temperatures ≥ 135.0°F. |
| Out of Range | Any temperature logged outside required operating boundaries. |
| Sanitation Check | Scheduled hygiene inspection, station sanitization, and contact-surface verification per shift. |

## Monitoring Metrics & Thresholds

- **Cold Holding Range**: `temperature_readings.temp_value` ≤ 40.0°F. Readings > 40.0°F increment out-of-range counts.
- **Hot Holding Range**: `temperature_readings.temp_value` ≥ 135.0°F. Readings < 135.0°F increment out-of-range counts.
- **Out of Range Count**: `COUNT(*)` in `temperature_readings` where `is_out_of_range = 1`. Chain total is 2 (`store_id = 1`: 1, `store_id = 4`: 1; Store 5: 0).
- **Sanitation Completion Total**: `COUNT(check_id)` in `sanitation_checks` where `status = 'COMPLETED'`. Total completed across stores on 2026-08-01 is 16.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `IN_RANGE` | Reading within safe refrigeration or hot holding thresholds (62 readings). | Yes |
| `OUT_OF_RANGE` | Reading breached safety bounds (2 readings: store 1 and store 4). | No |
| `COMPLETED` | Sanitation check performed and logged on schedule (16 records). | Yes |
| `MISSED` | Scheduled sanitation task not submitted within shift window. | No |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_01` returns 2 rows containing only stores with exceptions (`store_id` 1 and 4); Store 5 had 0 out-of-range readings and is omitted from exception summaries.
- `temperature_excursions` and `corrective_actions` contain 0 rows in the database despite 2 out-of-range readings in `temperature_readings`.
- All 16 records in `sanitation_checks` reflect completed checks on 2026-08-01 with zero incomplete or missed logs.
- Equipment-linked logs map to the 120 items in `equipment`; handheld probe readings lack direct `equipment_id` foreign keys.