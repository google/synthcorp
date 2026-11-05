# Store s05 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading exceeding standard limits logged in `temperature_readings` (1,281 total system rows). |
| Sanitation Check | Scheduled store hygiene checklist logged in `sanitation_checks` (320 rows across 2026-08-01 to 2026-08-20). |
| Food Safety Summary | Daily operational aggregation across `view_food_safety_log_summary_YYYY_MM_DD` views and `ops_mart_food_safety_daily` (98 rows). |
| Inspection Finding | Formal regulatory violation recorded in `inspection_findings` (3 rows dated 2026-08-11). |

## Metric Formulas and Thresholds

- **Cold Holding Safety**: Temperature ≤ 41°F derived from `temperature_readings.temp_value` for refrigeration units.
- **Hot Holding Safety**: Temperature ≥ 135°F derived from `temperature_readings.temp_value` for heated holding equipment.
- **Out of Range Count**: SUM(CASE WHEN `temperature_readings.is_out_of_range = 1` THEN 1 ELSE 0 END).
- **Sanitation Completion Rate**: COUNT(`sanitation_checks.check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`sanitation_checks.check_id`).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified on schedule. | Yes |
| `MISSED` | Required sanitation shift interval omitted by store staff. | No |
| `PASS` | Temperature reading within critical refrigeration/hot holding boundaries. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached food safety limits; requires corrective action. | No |

## Reporting Caveats

- Daily log summary views (`view_food_safety_log_summary_*`) contain 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- `ops_mart_food_safety_daily` records are limited to the window from 2026-08-12 to 2026-08-19 (98 rows).
- Only 1 formal record exists in `health_inspections` (timestamp 2026-08-10 10:00:00), generating the 3 findings on 2026-08-11.
- IoT telemetry alerts (`iot_alerts`, 40 rows) operate independently from manual store floor checks in `sanitation_checks`.