# Store s08 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring across operational stores as of 2026-08-09 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | A `temperature_readings` record breaching safe holding thresholds (refrigeration > 41°F or hot holding < 135°F). |
| Completed Check | A record in `sanitation_checks` logged as completed during daily operational shifts. |
| Log View | Daily snapshot table `view_food_safety_log_summary_YYYY_MM_DD` summarizing out-of-range events and audit counts. |

## 2. Metrics and Formulas

- **Out of Range Count** = COUNT(`temperature_readings.reading_id`) WHERE reading breaches cold/hot limits. Active incident stores: Store 4 (`out_of_range_count` = 1), Store 5 (`out_of_range_count` = 2).
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) ÷ scheduled checks; 144 checks logged between 2026-08-01 and 2026-08-09.
- **Monitoring Density** = Total temperature entries (576 rows) across 120 equipment assets.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `0` | Out of range readings count for Store s08 (compliant refrigeration and hot holding). | Yes |
| `1` | One temperature breach logged (`store_id` = 4). | No |
| `2` | Two temperature breaches logged (`store_id` = 5). | No |

## 4. Reporting Caveats

- Daily view `view_food_safety_log_summary_2026_08_07` has 0 rows, representing an unpopulated reporting snapshot on that date.
- Log summary views from 2026-08-01 through 2026-08-09 show between 0 and 3 rows daily across network stores.
- Store s08 had 722 tickets, 1,618 ticket items, and 16 Z-reports processed with zero temperature excursions logged.
- Operational equipment base includes 120 active equipment units with 146 grinder calibrations and 16 water filter changes.