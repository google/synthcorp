# Store Food Safety Log Monitoring Reference

System operational window: 2026-08-01 to 2026-08-11. Total logs: 704 `temperature_readings`, 176 `sanitation_checks`, 1 `health_inspections`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Warming equipment monitoring recorded in `temperature_readings`. |
| Sanitation Check | Scheduled store area and surface cleaning audit logged in `sanitation_checks`. |
| Excursion | Reading outside target safe operating limits requiring manual mitigation. |

## 2. Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `temp_value` < `min_temp_limit` OR `temp_value` > `max_temp_limit` from `temperature_readings`. Target: 0. Recorded value: `store_id = 1` has `out_of_range_count = 1`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`. Total completed network-wide: 176 checks.
- **Cold Holding Safety Limit** = `temp_value` <= 41°F read from `temperature_readings`.
- **Hot Holding Safety Limit** = `temp_value` >= 135°F read from `temperature_readings`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation protocol inspected and finalized. 176 records. | Yes |
| `IN_RANGE` | Equipment temperature within established limits. | Yes |
| `OUT_OF_RANGE` | Reading breaches critical threshold (e.g., `store_id = 1` count of 1). | No |
| `PENDING` | Scheduled inspection awaiting execution. | No |

## 4. Reporting Caveats

- `temperature_excursions` table contains 0 rows; the single out-of-range event for `store_id = 1` exists only in raw `temperature_readings` and summary views.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries filtering for 2026-08-07 return null aggregations.
- Health inspection on 2026-08-10 10:00:00 produced 3 records in `inspection_findings` dated 2026-08-11.
- `corrective_actions` contains 0 rows; resolutions to out-of-range alerts are not linked in relational tables.