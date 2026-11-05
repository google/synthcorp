# Store s06 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature log for refrigeration equipment maintained between 34°F and 40°F. |
| Hot Holding | Temperature log for cooked items maintained at or above 140°F. |
| Sanitation Check | Routine sanitation inspections logged in `sanitation_checks` (256 system rows). |
| Excursion | Any log where `reading_value` breaches defined upper or lower equipment limits. |

## Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 7` AND (`temp < min_temp` OR `temp > max_temp`). Store s06 evaluates to `out_of_range_count = 1` out of 1,024 records in `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ expected checks; system-wide volume is 256 completed checks between 2026-08-01 and 2026-08-16.
- **Store Food Safety Compliance** = Evaluated in `ops_mart_food_safety_daily` (51 rows system-wide); flag triggers review when daily excursions exceed 0.

## Status and Category Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check signed off. 256 system records. | Yes |
| `IN_RANGE` | Equipment reading within safe hold boundary. | Yes |
| `OUT_OF_RANGE` | Reading breached safety boundary. 1 record for Store s06 (`store_id = 7`). | No |
| `MISSED` | Required log window passed without reading submission. | No |

## Reporting Caveats

- Queries for Store s06 must filter on `store_id = 7`, reflecting exactly 1 out-of-range temperature event across the monitoring period ending 2026-08-16 15:30:00.
- `temperature_excursions` table contains 0 rows; excursions are captured directly in `temperature_readings` and aggregated in `ops_mart_food_safety_daily`.
- Snapshot views `view_food_safety_log_summary_*` fluctuate between 0 and 4 rows daily (e.g., 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15; 4 rows on 2026-08-10 and 2026-08-12).
- Only 1 record exists in `health_inspections` (timestamp 2026-08-10 10:00:00) with 3 related records in `inspection_findings`.