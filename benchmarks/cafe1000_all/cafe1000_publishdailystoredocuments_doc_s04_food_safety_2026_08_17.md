# Store s04 Food Safety Log Summary

Operational reference for refrigeration monitoring, hot holding, and sanitation checks across stores through 2026-08-17 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | Temperature reading breaching safe cold holding (> 41°F) or hot holding (< 135°F) thresholds. |
| Sanitation Check | Periodic food safety and cleanliness verification task logged in `sanitation_checks`. |
| Temperature Excursion | Flagged equipment event logged when an out-of-range status persists. |

## Metrics and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` from `temperature_readings`. Store 4 (`store_id = 4`) and Store 3 (`store_id = 3`) each have an out-of-range count of 1.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), evaluated over `sanitation_checks`.
- **Refrigeration Limit** = Reading in `temperature_readings.temp_value` > 41.0°F for refrigeration equipment units.
- **Hot Holding Limit** = Reading in `temperature_readings.temp_value` < 135.0°F for hot holding stations.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off. 272 total rows recorded. | Yes |
| `MISSED` | Sanitation check scheduled but not completed. | No |
| `IN_RANGE` | Equipment reading satisfies operational holding parameters. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits (Store 3: 1, Store 4: 1). | No |

## Reporting Caveats

- Out-of-range events are isolated: `store_id = 4` has 1 reading out of range, and `store_id = 3` has 1 reading out of range across all 1,088 `temperature_readings` records.
- System table `sanitation_checks` contains 272 completed checks from 2026-08-01 to 2026-08-17.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows; excursion analyses must query `temperature_readings` directly.
- Summary views `view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`, and `view_food_safety_log_summary_2026_08_15` report 0 rows.