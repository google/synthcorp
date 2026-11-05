# Store s08 Food Safety & Temperature Monitoring Reference

Operational monitoring summary for refrigeration, hot holding, and sanitation checks through 2026-08-27 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Point-in-time observation in `temperature_readings` (1,729 system rows). |
| Sanitation Check | Scheduled store hygiene verification in `sanitation_checks` (432 total records). |
| Out of Range Excursion | Logged temperature exceeding safe refrigeration or hot holding equipment boundaries. |
| Daily Safety Summary | Aggregated store-day compliance logged in `ops_mart_food_safety_daily` (178 rows). |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true` in `temperature_readings`. Across the network, `store_id = 8` (Store s08) recorded 1 out-of-range event and `store_id = 7` recorded 1 out-of-range event.
- **Sanitation Check Volume** = COUNT(`check_id`) FROM `sanitation_checks` between 2026-08-01 and 2026-08-27; all 432 logged checks reflect completed operational routines.
- **Daily Food Safety Status** = SUM(`out_of_range_count`) per store per date. Threshold > 0 triggers excursion review in `ops_mart_food_safety_daily`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check fulfilled and logged in `sanitation_checks`. | Yes |
| `IN_RANGE` | Holding temperature reading within normal equipment tolerance. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe limits; logged for store 7 and store 8. | No |

## 4. Reporting Caveats

- `ops_mart_food_safety_daily` stores historical rollups from 2026-08-12 to 2026-08-26 (178 rows); current date 2026-08-27 must be queried from `view_food_safety_log_summary_2026_08_27` (2 rows).
- Out-of-range temperature readings are isolated to exactly two stores: `store_id = 7` (count: 1) and `store_id = 8` (count: 1).
- Daily log summary views show 0 records on specific dates (2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26), indicating no excursion log postings on those dates.