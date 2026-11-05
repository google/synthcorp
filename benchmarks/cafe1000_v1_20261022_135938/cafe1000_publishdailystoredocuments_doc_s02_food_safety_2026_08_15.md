# Store s02 Food Safety Log Summary

Operational reference for store `s02` refrigeration, hot holding, and sanitation monitoring across operational logs through 2026-08-15 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Log | Single record in `temperature_readings` (960 rows total across chain) tracking unit thermal state. |
| Sanitation Check | Single record in `sanitation_checks` (240 rows total chain-wide, 2026-08-01 to 2026-08-15) verifying surface/station cleanliness. |
| Excursion | A reading falling strictly outside target operational range; note chain-wide table `temperature_excursions` currently contains 0 rows. |
| Daily Safety Summary | Aggregated row in `ops_mart_food_safety_daily` (38 rows across chain, 2026-08-12 to 2026-08-14) or dated `view_food_safety_log_summary_*` views. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Out-of-Range Count** = COUNT(`reading_id`) FROM `temperature_readings` WHERE `equipment_type = 'refrigeration'` AND (`reading_value` < 34.0 OR `reading_value` > 41.0).
- **Hot Holding Out-of-Range Count** = COUNT(`reading_id`) FROM `temperature_readings` WHERE `equipment_type = 'hot_holding'` AND `reading_value` < 135.0.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'completed'` ÷ COUNT(`check_id`) FROM `sanitation_checks`. Target is 1.00.
- **Food Safety Incident Rate** = COUNT(`incident_id`) FROM `incident_reports` (25 total across chain) WHERE `store_id = 's02'` AND `incident_type = 'food_safety'`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `completed` | Sanitation check executed and verified. | Yes |
| `missed` | Sanitation check scheduled but not completed. | No |
| `pass` | Temperature reading within defined tolerance limits. | Yes |
| `excursion` | Temperature reading violated critical limits. | No |

## 4. Reporting Caveats

- Daily views `view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`, and `view_food_safety_log_summary_2026_08_15` contain exactly 0 rows.
- Table `temperature_excursions` has 0 rows; identify out-of-spec readings directly from `temperature_readings` via numeric thresholds.
- Chain health inspection records (`health_inspections`: 1 row at 2026-08-10 10:00:00; `inspection_findings`: 3 rows on 2026-08-11) must not be joined to daily checklists without store filtering.