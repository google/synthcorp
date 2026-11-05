# Food Safety Log & Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A reading in `temperature_readings` exceeding cold refrigeration (>41°F) or hot holding (<135°F) limits. |
| Sanitation Check | Operational cleaning and hygiene log stored in `sanitation_checks` (432 completed records between 2026-08-01 and 2026-08-27). |
| Inspection Finding | Formal regulatory violation recorded in `inspection_findings` following a health inspection. |

## Monitoring Metrics

- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `out_of_range = TRUE` from `temperature_readings` (1,729 total rows); Store 7 recorded 1 event, Store 8 recorded 1 event, and Store 2 recorded 0 events.
- **Refrigeration Limit** = `temperature_value` must read ≤ 41.0°F from `temperature_readings.temperature_value`.
- **Hot Holding Limit** = `temperature_value` must read ≥ 135.0°F from `temperature_readings.temperature_value`.
- **Sanitation Completion Rate** = `COUNT(check_id WHERE status = 'COMPLETED')` ÷ scheduled checks from `sanitation_checks`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off (432 rows in `sanitation_checks`). | Yes |
| `PASS` | Temperature reading within mandatory safety boundaries. | Yes |
| `OUT_OF_RANGE` | Excursion flagged for intervention (1 reading at Store 7, 1 reading at Store 8). | No |

## Reporting Caveats

- Out-of-range temperature logs are isolated to `store_id = 7` (1 count) and `store_id = 8` (1 count); Store 2 maintained zero excursions across the 1,729 `temperature_readings`.
- Downstream mart table `ops_mart_food_safety_daily` (178 rows) spans 2026-08-12 to 2026-08-26, whereas source `sanitation_checks` spans 2026-08-01 to 2026-08-27.
- A single regulatory audit exists in `health_inspections` on 2026-08-10 10:00:00, generating 3 records in `inspection_findings` on 2026-08-11.
- Telemetry alerts in `iot_alerts` (54 rows from 12,960 `iot_readings`) operate on automated device sensors and do not overwrite manual entries in `temperature_readings`.