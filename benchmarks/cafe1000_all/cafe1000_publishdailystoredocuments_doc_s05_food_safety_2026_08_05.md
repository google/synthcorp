# Store s05 Food Safety Log Summary

Food safety monitoring across refrigeration, hot holding, and sanitation checks covering 2026-08-01 through 2026-08-05 (as of 2026-08-05 15:30:00).

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation of holding equipment in `temperature_readings` (320 rows). |
| Sanitation Check | Scheduled sanitization and hygiene verification logged in `sanitation_checks` (80 rows). |
| Out of Range | Reading where equipment temperature breaches safe refrigeration or hot holding bounds. |
| Excursion Event | Temperature anomaly flagged for audit; Store s05 logged 0 events. |

## Bespoke Metrics & Thresholds

- **Out-of-Range Incident Count** = COUNT(`reading_id`) from `temperature_readings` where reading exceeds safety tolerances. System total: `store_id` 1 = 1, `store_id` 2 = 1, `store_id` 8 = 1, and Store s05 (`store_id` 5) = 0.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks` across the active schedule (80 checks recorded across stores).
- **Daily Food Safety Log Volume** = COUNT(*) from daily summary views: 2 (2026-08-01), 1 (2026-08-02), 1 (2026-08-03), 3 (2026-08-04), 3 (2026-08-05).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `IN_RANGE` | Cold or hot holding temperature verified within operating bounds. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe threshold (3 total across chain). | No |

## Reporting Caveats

- Store s05 maintains zero out-of-range temperature records; all 3 system-wide deviations reside in `store_id` 1 (1 count), `store_id` 2 (1 count), and `store_id` 8 (1 count).
- The dedicated `temperature_excursions` table contains 0 rows; out-of-range analysis must pull directly from `temperature_readings` or `view_food_safety_log_summary_*`.
- Multi-store sanitation evaluations cover 80 total records across the 5-day monitoring window ending 2026-08-05.
- Log summary views span exactly 10 aggregate rows: 2 on 08-01, 1 on 08-02, 1 on 08-03, 3 on 08-04, and 3 on 08-05.