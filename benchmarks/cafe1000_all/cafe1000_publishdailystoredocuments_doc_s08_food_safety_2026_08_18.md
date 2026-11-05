# Store s08 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A `temperature_readings` entry falling outside specified cold or hot holding limits. |
| Sanitation Check | Scheduled store cleaning and sanitization task logged in `sanitation_checks`. |
| Food Safety Daily Log | Rollup of daily safety checks stored in `ops_mart_food_safety_daily`. |

## Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 6` AND (`temp_value` < `min_temp` OR `temp_value` > `max_temp`); store s08 recorded `out_of_range_count = 1` out of 1,152 network-wide readings.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks` (288 total completed records across all stores).
- **Cold Holding Threshold** = Temperature readings must remain between 33.0°F and 41.0°F; hot holding requires reading ≥ 135.0°F.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection or cleaning task verified and signed off. | Yes |
| `PENDING` | Scheduled inspection awaiting execution within shift window. | No |
| `EXCURSION` | Holding temperature logged outside parameter boundaries. | No |

## Reporting Caveats

- Store s08 maps directly to database identifier `store_id = 6`.
- The dataset records exactly 1 out-of-range temperature reading for `store_id = 6` out of 1,152 total rows in `temperature_readings`.
- `sanitation_checks` contains 288 rows covering the operational window from 2026-08-01 to 2026-08-18.
- Mart reporting table `ops_mart_food_safety_daily` contains 74 rows populated between 2026-08-12 and 2026-08-17.