# Store Food Safety Log Summary & Monitoring Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Periodic observation in `temperature_readings` (64 total rows) tracking cold and hot units. |
| Sanitation Check | Routine audit record in `sanitation_checks` (16 total rows) verifying station cleanliness. |
| Out of Range | Temperature reading exceeding maximum cold hold or falling below minimum hot hold limits. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) WHERE `temp_value` outside safe threshold. For 2026-08-01, exactly 2 readings breached limits: `store_id = 1` (1 count) and `store_id = 4` (1 count); store `s03` has 0 out of range.
- **Completed Sanitation Check Count** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`. All 16 logged checks for 2026-08-01 are completed.
- **Refrigeration Threshold** = Temperature reading read from `temperature_readings.temp_value` must be ≤ 41.0°F.
- **Hot Holding Threshold** = Temperature reading read from `temperature_readings.temp_value` must be ≥ 135.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged on schedule (16 records). | Yes |
| `IN_SPEC` | Temperature reading within legal refrigeration/hot holding boundaries (62 records). | Yes |
| `OUT_OF_RANGE` | Excursion reading triggering equipment inspection (2 records: `store_id` 1 and 4). | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_01` aggregates only the 2 stores with recorded excursions (`store_id` 1 and `store_id` 4); compliant stores like `s03` must be left-joined against `stores`.
- Formal incident escalation tables `temperature_excursions` and `incident_reports` contain 0 rows; out-of-range counts are sourced directly from `temperature_readings` and corroborated by 2 `iot_alerts`.
- All 16 records in `sanitation_checks` and 64 records in `temperature_readings` cover the operational window for date `2026-08-01`.