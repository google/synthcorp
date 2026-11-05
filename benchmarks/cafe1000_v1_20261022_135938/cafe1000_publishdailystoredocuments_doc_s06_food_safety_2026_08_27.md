# Store s06 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A `temperature_readings` record breaching safe refrigeration or hot holding thresholds. |
| Sanitation Check | A completed hygiene inspection entry stored in `sanitation_checks`. |
| Holding Unit | Refrigeration or hot holding equipment logged in `equipment` (120 units network-wide). |

## Food Safety Metrics and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`. In current logs, `store_id = 7` recorded 1, `store_id = 8` recorded 1, and Store s06 recorded 0 out of 1,729 total readings.
- **Sanitation Check Completion** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks`. The network completed 432 checks between 2026-08-01 and 2026-08-27.
- **Holding Compliance Rate** = (COUNT(`reading_id`) − Out of Range Count) ÷ COUNT(`reading_id`) from `temperature_readings`. Threshold target is 100%.

## Log Status Encodings

| Stored Value | Meaning | Counts in Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off. | Yes |
| `MISSED` | Sanitation check omitted during shift window. | No |
| `IN_RANGE` | Holding temperature within safe operational limits. | Yes |
| `OUT_OF_RANGE` | Temperature excursion logged; triggers corrective log. | No |

## Reporting Caveats

- Temperature excursions network-wide total 2: `store_id = 7` (1 count) and `store_id = 8` (1 count); Store s06 maintained zero excursions across the logging period.
- Operational logs cover 2026-08-01 through 2026-08-27 15:30:00 across 1,729 `temperature_readings` and 432 `sanitation_checks`.
- Aggregated operational reporting in `ops_mart_food_safety_daily` comprises 178 rows spanning 2026-08-12 to 2026-08-26.
- Formal external audit data records 1 inspection on 2026-08-10 10:00:00 (`health_inspections`) with 3 associated finding lines on 2026-08-11 (`inspection_findings`).