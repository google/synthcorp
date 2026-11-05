# Store s04 Food Safety Log Summary

Operational food safety monitoring covers 448 network-wide `temperature_readings` and 112 `sanitation_checks` between 2026-08-01 and 2026-08-07 across equipment inventories.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings` for reach-in and walk-in chillers. |
| Hot Holding | Warming unit checks in `temperature_readings` tracking minimum holding heat for prepared ingredients. |
| Sanitation Check | Routine shift-level surface, sanitizer bucket, and contact hygiene records logged in `sanitation_checks`. |
| Excursion | An out-of-range temperature reading breach; recorded 0 rows in `temperature_excursions`. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Excursion** = `temperature_readings.temperature` > 41.0°F for refrigeration equipment; flags breach if sustained.
- **Hot Holding Excursion** = `temperature_readings.temperature` < 135.0°F for hot food holding units.
- **Out-of-Range Reading Rate** = COUNT(CASE WHEN `out_of_range` = true THEN 1 END) ÷ COUNT(`reading_id`) from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(CASE WHEN `status` = 'COMPLETED' THEN 1 END) ÷ COUNT(`check_id`) from `sanitation_checks`.

## 3. Status and Reading Encodings

| Stored Value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified by staff. | Yes |
| `MISSED` | Scheduled sanitation routine was not completed in window. | No |
| `NORMAL` | Temperature reading within defined food safe tolerance. | Yes |
| `EXCURSION` | Temperature out of safe cold/hot thresholds; triggers alert. | No |

## 4. Reporting Caveats

- Daily views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_06` contain aggregated daily logs; `view_food_safety_log_summary_2026_08_07` contains 0 rows because logs close at end of business day.
- Table `corrective_actions` contains 0 rows; corrective action tracking is not yet integrated into operational store tables.
- System table `iot_alerts` logs 14 hardware events network-wide, but store sensor data is partitioned separately from manual log entries.
- Table `health_inspections` and `inspection_findings` contain 0 rows across the period.