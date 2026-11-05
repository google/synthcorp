# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature log for refrigeration units maintaining food at or below 41°F. |
| Hot Holding | Temperature log for warming units maintaining food at or above 135°F. |
| Sanitation Check | Scheduled hygiene and chemical concentration verification in `sanitation_checks`. |
| Out of Range | Equipment observation where `temp_f` breaches refrigeration or hot holding thresholds. |

## Monitoring Metrics

- **Refrigeration Excursion Count** = COUNT(`reading_id`) WHERE `temp_f` > 41.0 AND `unit_type = 'refrigeration'`. Network-wide total includes store_id 1 (`out_of_range_count` = 1) and store_id 8 (`out_of_range_count` = 1).
- **Hot Holding Excursion Count** = COUNT(`reading_id`) WHERE `temp_f` < 135.0 AND `unit_type = 'hot_holding'`. Store s03 logged 0 hot holding excursions.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), evaluated against 128 systemwide rows in `sanitation_checks`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged on schedule. | Yes |
| `IN_RANGE` | Equipment temperature meets food safety requirements. | Yes |
| `OUT_OF_RANGE` | Temperature reading outside safe cold/hot thresholds. | No |

## Reporting Caveats

- Systemwide logs contain 512 rows in `temperature_readings` and 128 rows in `sanitation_checks` spanning 2026-08-01 through 2026-08-08.
- Temperature excursions across the network are restricted to store_id 1 (1 reading) and store_id 8 (1 reading); Store s03 has 0 out-of-range readings.
- The `temperature_excursions` and `corrective_actions` tables contain 0 rows; all operational evaluations read from `temperature_readings`.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows due to log partition timing, whereas `view_food_safety_log_summary_2026_08_08` contains 2 rows.