# Store s06 Food Safety Log Summary

Operational tracking for Store s06 refrigeration, hot holding monitoring, and facility sanitation checks across the active operating window (2026-08-01 to 2026-08-26).

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment maintaining perishable inventory at or below 41.0°F. |
| Hot Holding | Heated display and staging equipment maintaining prepared food at or above 135.0°F. |
| Sanitation Check | Shift checklist entry in `sanitation_checks` recording required area cleanings. |
| Excursion | Any recorded temperature reading violating cold or hot holding target bounds. |

## Bespoke Metric Formulas and Thresholds

- **Cold Holding Excursion Rate** = COUNT(`temperature_readings.reading_id` WHERE `temp_f > 41.0` AND `equipment_type = 'REFRIGERATION'`) ÷ COUNT(`temperature_readings.reading_id`).
- **Hot Holding Excursion Rate** = COUNT(`temperature_readings.reading_id` WHERE `temp_f < 135.0` AND `equipment_type = 'HOT_HOLDING'`) ÷ COUNT(`temperature_readings.reading_id`).
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`sanitation_checks.check_id`).
- **Incident Escalation Count** = COUNT(`incident_reports.incident_id`) WHERE `store_id = 's06'`; 49 incident reports exist system-wide.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Task or sanitation inspection executed and signed off. 416 checks network-wide. | Yes |
| `MISSED` | Mandatory sanitation interval passed without check-in. | No |
| `IN_RANGE` | Equipment reading adheres to food safety holding boundaries. | Yes |
| `OUT_OF_RANGE` | Holding temperature deviation flagged during manual or IoT capture. | No |

## Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range temperature analysis must query raw records in `temperature_readings` (1,665 total rows) or `ops_mart_food_safety_daily` (166 total rows).
- Network sanitation logs total 416 records between 2026-08-01 and 2026-08-26; zero records populate `store_task_completions`.
- The single system health inspection occurred on 2026-08-10 10:00:00 (`health_inspections`: 1 row), producing 3 records in `inspection_findings` on 2026-08-11.
- Daily food safety views (`view_food_safety_log_summary_*`) record 0 exceptions on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26.