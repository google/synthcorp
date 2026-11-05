# Food Safety Log Summary & Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment temperature tracking logged in `temperature_readings`. |
| Hot Holding | Heated storage and holding unit verification logged in `temperature_readings`. |
| Sanitation Check | Routine hygiene inspection task documented in `sanitation_checks`. |
| Temperature Excursion | A logged reading breaching standard refrigeration or hot holding safety thresholds. |

## Bespoke Metrics & Thresholds

- **Out-of-range count** = COUNT(*) from `temperature_readings` where temperature values breach designated holding limits; yields 1 for `store_id = 4` and 2 for `store_id = 5`.
- **Cold holding threshold** = `temperature_readings.temperature` <= 41.0°F.
- **Hot holding threshold** = `temperature_readings.temperature` >= 135.0°F.
- **Completed sanitation checks** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'`; totals 144 completed checks across the system.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified (144 rows in `sanitation_checks`). | Yes |
| `OUT_OF_RANGE` | Holding temperature exceeded safe refrigeration or hot holding limit. | No |
| `NORMAL` | Holding temperature recorded within prescribed limits. | Yes |

## Reporting Caveats

- Dedicated tracking table `temperature_excursions` contains 0 rows; all excursion metrics derive directly from the 576 rows in `temperature_readings`.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows due to missing daily aggregation.
- Out-of-range readings are isolated entirely to `store_id = 4` (1 reading) and `store_id = 5` (2 readings); other stores recorded 0 out-of-range events.
- Monitoring data spans 2026-08-01 to 2026-08-09 up to snapshot timestamp 2026-08-09 15:30:00.