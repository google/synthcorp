# Store s05 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage monitored in `temperature_readings` (must remain ≤ 41.0°F). |
| Hot Holding | Heated holding equipment monitored in `temperature_readings` (must remain ≥ 135.0°F). |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (416 total system rows). |
| Temperature Excursion | Any recorded reading where temperature violates operational safety boundaries. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Excursion** = `temperature_readings.temperature` > 41.0°F for refrigeration equipment.
- **Hot Holding Excursion** = `temperature_readings.temperature` < 135.0°F for hot holding stations.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`sanitation_checks.check_id`).
- **Daily Food Safety Incident Count** = COUNT(*) from daily rollup views (`view_food_safety_log_summary_*`).

## 3. Status Encodings

| Stored value | Meaning | Counts in compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection or cleaning task fully executed. | Yes |
| `MISSED` | Scheduled sanitation interval passed without entry. | No |
| `IN_RANGE` | Equipment temperature within defined critical control limits. | Yes |
| `OUT_OF_RANGE` | Temperature reading failed safety threshold; requires corrective action. | No |

## 4. Reporting Caveats

- The physical table `temperature_excursions` contains 0 rows; out-of-range occurrences must be calculated directly from `temperature_readings` (1,665 total rows) or extracted from `ops_mart_food_safety_daily` (166 rows).
- Specific calendar dates returned 0 rows in `view_food_safety_log_summary_*`: 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26.
- All store s05 timestamps are logged under timezone `America/Los_Angeles`; operational log dates span 2026-08-01 through 2026-08-26.
- The `corrective_actions` table contains 0 rows; remediation logs must not be inner-joined.