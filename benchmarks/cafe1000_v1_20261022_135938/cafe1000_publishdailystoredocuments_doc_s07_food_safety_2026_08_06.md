# Store s07 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` tracking refrigeration or hot holding units. |
| Excursion | A `temperature_readings` entry outside safe operational boundaries. |
| Sanitation Check | Surface hygiene inspection logged in `sanitation_checks` (96 total records). |

## Metrics and Thresholds

- **Cold Holding Threshold** = `temperature` > 41.0°F in `temperature_readings` for refrigeration equipment.
- **Hot Holding Threshold** = `temperature` < 135.0°F in `temperature_readings` for warming equipment.
- **Out of Range Count** = COUNT(`id`) in `temperature_readings` where temperature breaches holding limits. Store s07 (`store_id` = 7) recorded exactly 1 out-of-range reading. Network total is 3 across all 384 readings (`store_id` 3: 1, `store_id` 7: 1, `store_id` 8: 1).
- **Sanitation Completion Rate** = COUNT(`id`) WHERE `status = 'COMPLETED'` in `sanitation_checks` divided by scheduled checks.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `REFRIGERATION` | Cold holding unit monitored for chill maintenance. | Yes |
| `HOT_HOLDING` | Hot holding station monitored for minimum heat. | Yes |
| `COMPLETED` | Sanitation procedure executed and verified. | Yes |
| `PENDING` | Sanitation procedure scheduled but not yet completed. | No |

## Reporting Caveats

- Out-of-range counts are strictly limited to `store_id` IN (3, 7, 8) with exactly 1 excursion each; all other stores have 0 out-of-range readings.
- The `temperature_excursions` and `corrective_actions` tables contain 0 rows; all excursion analysis must derive directly from `temperature_readings`.
- Food safety summaries in views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_06` contain between 1 and 3 rows per day.
- Monitoring data spans 2026-08-01 through 2026-08-06 15:30:00; readings outside this operational window do not exist.