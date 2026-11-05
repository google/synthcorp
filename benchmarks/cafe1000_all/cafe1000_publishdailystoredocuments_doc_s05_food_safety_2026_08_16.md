# Store s05 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Monitored log in `temperature_readings` tracking refrigeration and hot holding equipment. |
| Sanitation Check | Daily hygiene and operational sanitization log in `sanitation_checks`. |
| Out of Range Excursion | Thermal observation breaching safe thresholds; Store s05 (`store_id = 7`) has `out_of_range_count = 1`. |

## Bespoke Metrics

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 7` AND `status = 'OUT_OF_RANGE'`. Evaluates to 1 out of 1,024 system readings.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled across 256 `sanitation_checks`.
- **Refrigeration Hold Limit** = Stored temperature in `temperature_readings` > 41°F triggers out-of-range flag.
- **Hot Holding Limit** = Stored temperature in `temperature_readings` < 135°F triggers out-of-range flag.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified | Yes |
| `MISSED` | Scheduled sanitation check skipped | No |
| `IN_RANGE` | Holding temperature within safe legal bands | Yes |
| `OUT_OF_RANGE` | Holding temperature excursion; logged 1 time for `store_id = 7` | No |

## Reporting Caveats

- System operational window for 1,024 `temperature_readings` and 256 `sanitation_checks` spans 2026-08-01 through 2026-08-16.
- `ops_mart_food_safety_daily` contains 51 rows covering 2026-08-12 through 2026-08-15.
- Specific daily views (`view_food_safety_log_summary_2026_08_07`, `2026_08_13`, and `2026_08_15`) contain 0 rows; other dates report 1 to 4 rows.
- The single chain-wide `health_inspections` entry occurred on 2026-08-10 10:00:00, with 3 `inspection_findings` recorded on 2026-08-11.