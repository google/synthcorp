# Store s08 Food Safety & Sanitation Reference

Operational monitoring reference for refrigeration, hot holding, and sanitation logging across store locations, including Store s08.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Point-in-time observation in `temperature_readings` monitoring cold or hot holding equipment. |
| Sanitation Check | Routine sanitation task execution logged in `sanitation_checks`. |
| Out-of-Range Event | Temperature observation breaching holding safety thresholds; logged inline in `temperature_readings`. |
| Inspection Finding | Documented violation item in `inspection_findings` resulting from a `health_inspections` event. |

## 2. Bespoke Metric Formulas and Thresholds

- **Cold Holding Compliance Rate** = COUNT(CASE WHEN `temperature_readings.temp_value` <= 41.0 THEN 1 END) ÷ COUNT(`temperature_readings.reading_id`). Refrigeration threshold is <= 41.0°F.
- **Hot Holding Compliance Rate** = COUNT(CASE WHEN `temperature_readings.temp_value` >= 135.0 THEN 1 END) ÷ COUNT(`temperature_readings.reading_id`). Hot holding threshold is >= 135.0°F.
- **Sanitation Completion Rate** = COUNT(CASE WHEN `sanitation_checks.status` = 'COMPLETED' THEN 1 END) ÷ COUNT(`sanitation_checks.check_id`). Network total across all stores is 320 checks.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified by store staff. | Yes |
| `IN_RANGE` | Equipment temperature measured within standard parameters. | Yes |
| `OUT_OF_RANGE` | Equipment temperature outside food safety limits. | No |
| `MISSED` | Required daily sanitation task was not logged during the operational window. | No |

## 4. Reporting Caveats

- `temperature_readings` contains 1,281 records from 2026-08-01 to 2026-08-20, while `temperature_excursions` contains 0 rows; out-of-range events must be derived directly from `temperature_readings`.
- Daily summary views `view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`, `view_food_safety_log_summary_2026_08_15`, and `view_food_safety_log_summary_2026_08_20` return 0 rows.
- Network health inspection history consists of 1 record in `health_inspections` on 2026-08-10 10:00:00 and 3 records in `inspection_findings` dated 2026-08-11.
- Aggregate reporting in `ops_mart_food_safety_daily` contains 98 records and is restricted to dates between 2026-08-12 and 2026-08-19.