# Store s02 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation audit queries across company stores as of 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding monitoring entry recorded in `temperature_readings`. |
| Hot Holding Log | High-temperature monitoring entry for warming equipment in `temperature_readings`. |
| Out-of-Range Event | Logged reading violating safe equipment temperature threshold bands. |
| Sanitation Check | Shift checklist entry recorded in `sanitation_checks` verifying unit cleaning protocols. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) in `temperature_readings` exceeding defined equipment thresholds. Network records show `store_id = 1` had 2 out-of-range readings, and `store_id = 6` had 1 out-of-range reading.
- **Sanitation Completion Total** = COUNT(`check_id`) in `sanitation_checks` where verification is marked complete (304 enterprise rows recorded between 2026-08-01 and 2026-08-19).
- **Refrigeration Hold Threshold** = Equipment temperature must not exceed 41.0°F reading value.
- **Hot Holding Threshold** = Equipment temperature must remain at or above 135.0°F reading value.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified by shift lead. | Yes |
| `MISSED` | Scheduled check window elapsed without submission. | No |
| `FLAGGED` | Temperature reading out of range; requires corrective action. | No |

## 4. Reporting Caveats

- Store s02 logged zero out-of-range readings; all 3 system excursions belong to `store_id = 1` (2) and `store_id = 6` (1).
- Total system volume spans 1,217 `temperature_readings` and 304 `sanitation_checks` between 2026-08-01 and 2026-08-19.
- A single health inspection occurred on 2026-08-10 10:00:00 (`health_inspections` = 1 row) yielding 3 `inspection_findings` dated 2026-08-11.
- `ops_mart_food_safety_daily` contains 85 rows covering only 2026-08-12 to 2026-08-18; reporting prior to 2026-08-12 must query base tables.