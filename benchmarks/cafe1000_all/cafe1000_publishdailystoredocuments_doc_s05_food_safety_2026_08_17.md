# Store s05 Food Safety Log Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Recorded equipment thermal observation in `temperature_readings` (1,088 total rows). |
| Sanitation Check | Task completion event in `sanitation_checks` (272 total rows between 2026-08-01 and 2026-08-17). |
| Out of Range Event | Temperature reading deviating from cold refrigeration or hot holding safety thresholds. |

## Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` in `temperature_readings`. For the reporting period, `store_id = 3` has 1, `store_id = 4` has 1, and Store s05 has 0.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks` divided by total scheduled checks.
- **Log Summary Volume** = Row count from `view_food_safety_log_summary_YYYY_MM_DD` (ranges from 0 to 4 rows per logged day).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection or cleaning task executed and signed off. | Yes |
| `IN_RANGE` | Equipment reading within safe thermal thresholds across 1,088 records. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits (store 3: 1, store 4: 1). | No |

## Reporting Caveats

- Store s05 has 0 out-of-range temperature readings; out-of-range events in the network are strictly limited to `store_id` 3 (1 count) and `store_id` 4 (1 count).
- The dedicated table `temperature_excursions` contains 0 rows; all excursion tracking is read directly from `temperature_readings`.
- Daily views `view_food_safety_log_summary_YYYY_MM_DD` returned 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- Aggregated operational reporting in `ops_mart_food_safety_daily` contains 62 rows restricted to the window 2026-08-12 through 2026-08-16.