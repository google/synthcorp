# Store s02 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Periodic temperature measurements of chillers and reach-in units in `temperature_readings`. |
| Hot Holding Log | Continuous monitoring verifying heated foods remain above standard holding minimums. |
| Out-of-Range Reading | A log entry breaching safe upper or lower critical control limits (`out_of_range_count`). |
| Sanitation Check | Scheduled store cleanliness, chemical dispenser, and touchpoint audit in `sanitation_checks`. |

## Food Safety Metrics & Thresholds

- **Out-of-Range Incidents** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` (Store `s02` / `store_id = 3` has `out_of_range_count = 1`).
- **Cold Holding Standard** = `reading_temp` BETWEEN 32.0°F AND 41.0°F; readings above 41.0°F trigger excursion logging.
- **Hot Holding Standard** = `reading_temp` >= 135.0°F; readings below 135.0°F require food discard or reheat.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`scheduled_checks`).

## Status Encodings

| Stored Value | Meaning | Food Safety Compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit or log verified and executed on schedule. | Yes |
| `IN_RANGE` | Equipment temperature logged within safe tolerance boundaries. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached HACCP limits; requires corrective action. | No |
| `MISSED` | Scheduled measurement window lapsed with no entry. | No |

## Reporting Caveats

- Store `s02` (`store_id = 3`) logged exactly 1 out-of-range temperature excursion out of 896 total network readings (operational window: 2026-08-01 to 2026-08-14).
- 224 total chain-wide `sanitation_checks` exist; summary views for 2026-08-07 and 2026-08-13 return 0 rows due to reporting lag.
- The single network health inspection occurred on 2026-08-10 10:00:00, producing 3 `inspection_findings` recorded on 2026-08-11.
- `ops_mart_food_safety_daily` contains only 26 aggregate rows covering 2026-08-12 to 2026-08-13; earlier dates require direct queries against `temperature_readings`.