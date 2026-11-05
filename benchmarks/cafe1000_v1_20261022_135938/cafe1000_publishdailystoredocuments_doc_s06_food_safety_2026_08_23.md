# Store s06 Food Safety Log Summary Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration temperature log stored in `temperature_readings` (safe target ≤ 41°F). |
| Hot Holding | Heated holding cabinet temperature log in `temperature_readings` (safe target ≥ 135°F). |
| Sanitation Check | Facility hygiene verification logged in `sanitation_checks` across operating shifts. |
| Food Safety Daily | Daily compliance aggregation stored in `ops_mart_food_safety_daily`. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Out-of-Range** = Count of `temperature_readings` where `temp_f > 41.0` for refrigeration units.
- **Hot Holding Out-of-Range** = Count of `temperature_readings` where `temp_f < 135.0` for warming equipment.
- **Sanitation Check Completion Rate** = SUM(CASE WHEN `status = 'COMPLETED'` THEN 1 ELSE 0 END) ÷ COUNT(`check_id`) from `sanitation_checks`.
- **Equipment Excursion Alert** = Breaches triggering records in `iot_alerts` (46 total systemwide rows across IoT equipment).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified by staff | Yes |
| `PENDING` | Scheduled inspection awaiting execution | No |
| `OUT_OF_RANGE` | Measured temperature violated safe operating thresholds | No |
| `IN_RANGE` | Measured temperature within regulatory limits | Yes |

## 4. Reporting Caveats

- Systemwide `temperature_readings` has 1,473 rows, while dedicated table `temperature_excursions` contains 0 rows; out-of-range events must be queried directly from `temperature_readings` or `iot_alerts` (46 rows).
- The network table `sanitation_checks` contains 368 records spanning 2026-08-01 through 2026-08-23.
- Aggregated mart `ops_mart_food_safety_daily` contains 129 rows active only from 2026-08-12 to 2026-08-22.
- The snapshot views `view_food_safety_log_summary_YYYY_MM_DD` contain 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.