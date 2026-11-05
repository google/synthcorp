# Store s03 Food Safety Log Summary

Refrigeration, hot holding monitoring, and sanitation audit tracking across the operational window (2026-08-01 to 2026-08-16).

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading failing threshold specifications in `temperature_readings`. |
| Sanitation Check | Scheduled inspection logged in `sanitation_checks` (256 total network records). |
| Health Inspection | Regulatory compliance audit logged in `health_inspections` (1 network record on 2026-08-10 10:00:00). |
| Inspection Finding | Documented violation logged in `inspection_findings` (3 network records on 2026-08-11). |

## Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 7` AND `is_out_of_range = TRUE`. Store s03 logged `out_of_range_count = 1` across 1,024 system-wide temperature readings.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`). Evaluated daily per store against required shifts.
- **Excursion Resolution Time** = `resolved_at` − `detected_at` from `temperature_readings`. Threshold is < 120 minutes before mandatory stock disposition.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged on schedule. | Yes |
| `MISSED` | Mandatory sanitation interval lapsed without logging. | No |
| `IN_RANGE` | Equipment reading within prescribed food safety bounds. | Yes |
| `OUT_OF_RANGE` | Temperature reading outside safe threshold; requires review. | No |

## Reporting Caveats

- For Store s03 (`store_id = 7`), exactly 1 temperature reading is recorded out of range across the monitoring window; system-wide `temperature_excursions` table contains 0 rows.
- Table `corrective_actions` contains 0 rows; remediation actions for the out-of-range event must be reconciled directly from shift notes.
- System table `ops_mart_food_safety_daily` covers 51 rows spanning only 2026-08-12 through 2026-08-15; queries prior to 2026-08-12 must aggregate base tables `temperature_readings` and `sanitation_checks`.
- Daily views `view_food_safety_log_summary_*` contain 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.