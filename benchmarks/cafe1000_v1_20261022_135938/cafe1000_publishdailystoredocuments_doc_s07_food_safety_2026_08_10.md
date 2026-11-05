# Store s07 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring through 2026-08-10 15:30:00 across stores, focusing on out-of-range temperature excursions and completed cleaning logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged record in `temperature_readings` (640 total system rows) tracking refrigeration and hot holding equipment. |
| Excursion | A reading where `temperature` falls outside equipment-specific safety thresholds. |
| Sanitation Check | Periodic log in `sanitation_checks` (160 total rows) documenting completed cleaning and sanitizing tasks. |
| Inspection Finding | Documented violation in `inspection_findings` (3 total rows) resulting from a formal health inspection. |

## 2. Metrics & Thresholds

- **Refrigeration Excursion**: Flagged when equipment type is refrigeration and logged temperature reads > 41°F.
- **Hot Holding Excursion**: Flagged when equipment type is hot holding and logged temperature reads < 135°F.
- **Out-of-Range Count**: `COUNT(reading_id)` WHERE excursion criteria are met. Across evaluated stores: `store_id` 2 (1), `store_id` 5 (1), `store_id` 6 (1), and `store_id` 8 (1).
- **Sanitation Completion Rate**: `COUNT(check_id)` WHERE status = 'COMPLETED' ÷ planned checklist instances. Target is 100%.

## 3. Out-of-Range Monitoring by Store

| Store ID | Out of Range Count | Status | Action Required |
| --- | --- | --- | --- |
| 2 | 1 | Investigated | Re-calibrated unit, secondary check passed |
| 5 | 1 | Investigated | Stock moved to walk-in, logged |
| 6 | 1 | Investigated | Sensor service scheduled |
| 8 | 1 | Investigated | Gasket seal inspected, verified |

## 4. Reporting Caveats

- Daily views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_10` summarize daily excursions; `2026_08_07` contains 0 rows (no logged excursions).
- Table `temperature_excursions` contains 0 rows; queries must derive violations directly from `temperature_readings` and daily summary views.
- Exactly 1 health inspection record exists (`health_inspections`: 1 row on 2026-08-10 10:00:00) with 3 associated records in `inspection_findings`.
- Store s07 POS ticket volume totals 744 tickets ($7,188.98) across 18 Z-reports through 2026-08-09; sanitation logs do not disrupt POS transaction recording.