# Store s05 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation logging for Store s05 (`store_id = 6`) across the operational period ending 2026-08-18 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | A record in `temperature_readings` where temperature breaches safe holding boundaries. |
| Sanitation Check | A completed hygiene inspection logged in `sanitation_checks`. |
| Food Safety Daily Log | Rollup in `ops_mart_food_safety_daily` combining holding temps and sanitation status. |

## Bespoke Metrics & Thresholds

- **Refrigeration Threshold**: Breached when `temperature_readings.temperature_f > 41.0` for cold units.
- **Hot Holding Threshold**: Breached when `temperature_readings.temperature_f < 135.0` for hot units.
- **Out of Range Count** = COUNT(`temperature_readings.reading_id`) WHERE `is_out_of_range = TRUE`. Store s05 (`store_id = 6`) recorded exactly `out_of_range_count = 1`.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ scheduled checks.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `OUT_OF_RANGE` | Temperature reading outside safe parameters. Exactly 1 reading for `store_id = 6`. | No |
| `IN_RANGE` | Holding unit operating within standard parameters. | Yes |

## Reporting Caveats

- Store s05 corresponds strictly to database key `store_id = 6` in food safety monitoring logs.
- Across the network, `temperature_readings` holds 1,152 total records and `sanitation_checks` holds 288 records between 2026-08-01 and 2026-08-18.
- The reporting view `view_food_safety_log_summary_2026_08_07` returned 0 rows, representing an empty log partition for that date.
- Dedicated excursion rows in `temperature_excursions` remain at 0; out-of-range events are tracked directly within `temperature_readings`.