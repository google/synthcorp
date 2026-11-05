# Store s02 Food Safety Log Summary Reference

Operational monitoring reference for commercial refrigeration, hot holding, and sanitation checks across stores, covering 1,024 temperature readings and 256 sanitation checks from 2026-08-01 to 2026-08-16.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Temperature maintenance monitoring for heated items in `temperature_readings`. |
| Sanitation Check | Timed checklist execution logged in `sanitation_checks` (256 rows system-wide). |
| Temperature Excursion | Any reading outside defined critical limits (`out_of_range_count = 1` for `store_id = 7`). |

## Bespoke Metrics & Thresholds

- **Cold Holding Safety Limit**: `temperature_readings.temperature` must measure ≤ 41.0°F.
- **Hot Holding Safety Limit**: `temperature_readings.temperature` must measure ≥ 135.0°F.
- **Out of Range Count**: SUM(`is_out_of_range`) from `temperature_readings`. Store s02 (`store_id = 7`) recorded `out_of_range_count = 1`.
- **Sanitation Check Completion**: COUNT(`check_id`) from `sanitation_checks` WHERE `status = 'COMPLETED'`.

## Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified by shift lead. | Yes |
| `IN_RANGE` | Holding temperature within safe critical control limits. | Yes |
| `OUT_OF_RANGE` | Holding temperature breached safety limits (flagged excursion). | No |
| `MISSED` | Scheduled sanitation interval lapsed without submission. | No |

## Reporting Caveats

- Store s02 corresponds to `store_id = 7` in log aggregations, showing exactly 1 out-of-range temperature event across the 16-day window.
- The snapshot views `view_food_safety_log_summary_*` contain 0 records on dates 2026-08-07, 2026-08-13, and 2026-08-15; queries must account for sparse view dates.
- System table `ops_mart_food_safety_daily` is populated only from 2026-08-12 to 2026-08-15 (51 rows total).
- The single facility inspection occurred on 2026-08-10 10:00:00 (`health_inspections`), resulting in 3 rows logged in `inspection_findings` on 2026-08-11.