# Store s07 Food Safety & Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Logged reading exceeding refrigeration or hot holding thresholds in `temperature_readings`. |
| Sanitation Check | Scheduled store hygiene verification recorded in `sanitation_checks` (256 network rows). |
| Out of Range Reading | Any log where `is_out_of_range = 1` across cold storage or hot holding equipment. |

## Monitoring Metrics

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 7` AND `is_out_of_range = 1`. Ground truth for Store s07 is exactly 1.
- **Refrigeration Threshold** = Temperature readings where `temperature` > 40.0°F from `temperature_readings`.
- **Hot Holding Threshold** = Temperature readings where `temperature` < 140.0°F from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Inspection or sanitation routine logged within schedule window. | Yes |
| `FLAGGED` | Temperature reading outside safe parameters (`is_out_of_range = 1`). | No |
| `MISSED` | Mandatory interval elapsed with no entry logged. | No |

## Reporting Caveats

- Store s07 reflects `store_id = 7` with `out_of_range_count = 1` out of 1,024 network-wide readings logged between 2026-08-01 and 2026-08-16.
- The 256 network `sanitation_checks` records produce 0 rows in daily summary views `view_food_safety_log_summary_2026_08_07`, `2026_08_13`, and `2026_08_15`.
- A single health inspection occurred on 2026-08-10 at 10:00:00 generating 3 inspection findings on 2026-08-11; do not join directly to routine operational logs.
- The pre-aggregated mart `ops_mart_food_safety_daily` contains 51 rows and covers only 2026-08-12 through 2026-08-15; query base log tables for earlier dates.