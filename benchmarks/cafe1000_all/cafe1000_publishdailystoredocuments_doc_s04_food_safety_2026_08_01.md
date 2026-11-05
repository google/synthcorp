# Store s04 Food Safety Log Summary

Operational reference for refrigeration, hot holding compliance, and sanitation monitoring as of 2026-08-01 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A record in `temperature_readings` where measured values breach cold storage or hot holding thresholds. |
| Sanitation Check | Task logged in `sanitation_checks` validating store clean-down and sanitation protocol completion. |
| Excursion Event | Trigger where `is_out_of_range = 1` generating an incident flag or IoT alert. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`; Store 4 (`store_id = 4`) logged 1 excursion; Store 1 (`store_id = 1`) logged 1 excursion.
- **Sanitation Completion Rate** = COUNT(`sanitation_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`sanitation_id`); 16 checks executed on 2026-08-01 across network locations.
- **Refrigeration Holding Threshold** = Measured value in `temperature_readings.temperature` > 40.0°F.
- **Hot Holding Threshold** = Measured value in `temperature_readings.temperature` < 140.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and completed. | Yes |
| `NORMAL` | Temperature reading within safe operational parameters. | Yes |
| `OUT_OF_RANGE` | Temperature excursion breaching safety limits (1 reading at Store 4). | No |
| `PENDING` | Scheduled sanitation check not yet performed. | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_01` contains exactly 2 rows representing stores with excursions: `store_id = 1` (1 out of range) and `store_id = 4` (1 out of range).
- The network contains 64 total rows in `temperature_readings` and 16 completed rows in `sanitation_checks` for date 2026-08-01.
- IoT device sensor logs in `iot_readings` (480 rows) feed `iot_alerts` (2 rows), corresponding directly to the two store excursions.