# Store s04 Food Safety Log Summary

Operational refrigeration, hot holding, and sanitation compliance monitoring reference for store s04 (`store_id = 7`) from 2026-08-01 through 2026-08-16 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading exceeding cold-hold or falling below hot-hold critical control limits. |
| Sanitation Check | Scheduled store-level hygiene task recorded in `sanitation_checks` (256 chainwide rows). |
| Temperature Reading | Point-in-time equipment observation recorded in `temperature_readings` (1,024 chainwide rows). |
| Food Safety Daily Summary | Daily store-level food safety rollup view in `ops_mart_food_safety_daily` (51 rows). |

## Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` AND `store_id = 7`. Store s04 logged exactly `out_of_range_count = 1`.
- **Sanitation Check Completion Rate** = COUNT(`check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`check_id`) across scheduled operational windows.
- **Refrigeration Safe Band** = `temp_value <= 41.0` (°F) read from `temperature_readings.temp_value`.
- **Hot Holding Safe Band** = `temp_value >= 135.0` (°F) read from `temperature_readings.temp_value`.

## Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and completed on shift | Yes |
| `MISSED` | Scheduled sanitation check skipped or untracked | No |
| `PASS` | Temperature observation within calibrated food safe range | Yes |
| `FAIL` | Out-of-range temperature excursion detected | No |

## Reporting Caveats

- Store s04 queries must filter on `store_id = 7`; the system maps store s04 directly to primary key 7.
- The single out-of-range event for store s04 did not log to `temperature_excursions` or `corrective_actions` (both tables have 0 rows).
- Summary views `view_food_safety_log_summary_2026_08_07`, `_2026_08_13`, and `_2026_08_15` contain 0 rows chainwide; null days must be handled in reporting aggregates.
- Observation window for 2026-08-16 concludes at the simulation timestamp of 15:30:00, representing an incomplete daypart.