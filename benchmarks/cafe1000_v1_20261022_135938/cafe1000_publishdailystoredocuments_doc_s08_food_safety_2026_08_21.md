# Store s08 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitored to maintain internal temperatures at or below 41°F. |
| Hot Holding | Warming equipment monitored to maintain internal temperatures at or above 135°F. |
| Excursion Reading | Temperature log record violating established cold or hot holding critical control limits. |
| Sanitation Check | Scheduled health, surface, and station cleanliness audit logged in `sanitation_checks`. |

## Bespoke Metrics & Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`; evaluates to 1 for `store_id` = 8 and 1 for `store_id` = 3 across 1,345 total `temperature_readings`.
- **Completed Sanitation Checks** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`; evaluates across 336 total rows in `sanitation_checks` (operational window 2026-08-01 to 2026-08-21).
- **Cold Holding Safety Limit** = `temperature_reading` <= 41.0°F for equipment mapped to cold storage.
- **Hot Holding Safety Limit** = `temperature_reading` >= 135.0°F for equipment mapped to hot holding.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Scheduled sanitation routine omitted or unlogged. | No |
| `IN_RANGE` | Monitored unit temperature within safe limits. | Yes |
| `OUT_OF_RANGE` | Monitored unit temperature breached critical threshold. | No |

## Reporting Caveats

- Systemwide out-of-range temperature records are restricted to `store_id` 3 (1 count) and `store_id` 8 (1 count); all remaining stores logged zero excursions.
- Downstream tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events must be queried directly from `temperature_readings`.
- Summary view `view_food_safety_log_summary_2026_08_21` generated 2 records as of simulation timestamp 2026-08-21 15:30:00.
- Daily food safety views (`view_food_safety_log_summary_*`) produced 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.