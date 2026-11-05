# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Check | Daily cold holding log evaluated against safe threshold (≤ 41.0°F). |
| Hot Holding Check | Daily hot holding monitoring evaluated against safe threshold (≥ 135.0°F). |
| Sanitation Check | Documented operational hygiene inspection logged in `sanitation_checks`. |
| Out of Range Reading | Sensor or manual reading violating holding limits (`out_of_range_count`). |

## Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) in `temperature_readings` where values breach equipment limits; `store_id = 3` has 1 out-of-range count, and `store_id = 8` has 1 out-of-range count.
- **Sanitation Checks Completed** = COUNT(`check_id`) from `sanitation_checks` where status confirms execution (enterprise total: 336 records).
- **Cold Holding Threshold** = `temperature_value` ≤ 41.0°F read from `temperature_readings` (table total: 1,345 records).
- **Hot Holding Threshold** = `temperature_value` ≥ 135.0°F read from `temperature_readings`.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `PASS` | Temperature reading within mandatory food safety boundaries. | Yes |
| `FAIL` | Out-of-range temperature excursion logged. | Yes |
| `COMPLETED` | Scheduled sanitation routine performed and recorded. | Yes |
| `PENDING` | Log scheduled but not yet submitted by shift lead. | No |

## Reporting Caveats

- Out-of-range holding readings across the estate are isolated strictly to `store_id = 3` (count: 1) and `store_id = 8` (count: 1).
- Operational window for `sanitation_checks` covers 2026-08-01 through 2026-08-21 across 336 logs.
- Downstream mart table `ops_mart_food_safety_daily` covers 107 records spanning 2026-08-12 to 2026-08-20.
- Daily food safety view counts vary by date (e.g., `view_food_safety_log_summary_2026_08_21` contains 2 rows; 2026-08-07 and 2026-08-13 contain 0 rows).