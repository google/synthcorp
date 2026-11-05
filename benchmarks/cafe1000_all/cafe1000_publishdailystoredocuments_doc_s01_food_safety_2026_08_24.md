# Store s01 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation logging across stores between 2026-08-01 and 2026-08-24.

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged entry in `temperature_readings` tracking refrigeration and hot holding units. |
| Out of Range | Temperature reading exceeding refrigeration limits (> 41°F) or falling below hot holding limits (< 135°F). |
| Sanitation Check | Scheduled store-level checklist recorded in `sanitation_checks`. |

## Metric Formulas and Thresholds

- **Out of Range Reading Count** = `COUNT(reading_id)` WHERE `temp_status = 'OUT_OF_RANGE'` from `temperature_readings`. Observed baseline: `store_id = 3` has `out_of_range_count = 1`.
- **Refrigeration Holding Compliance** = `COUNT(reading_id)` WHERE `temp_f <= 41.0` ÷ `COUNT(reading_id)` from `temperature_readings`. Threshold: 100%.
- **Hot Holding Compliance** = `COUNT(reading_id)` WHERE `temp_f >= 135.0` ÷ `COUNT(reading_id)` from `temperature_readings`. Threshold: 100%.
- **Sanitation Completion Rate** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` ÷ scheduled checks from `sanitation_checks`. Target: 1.00 (384 completed network-wide).

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation protocol executed and signed off. 384 total rows. | Yes |
| `IN_RANGE` | Equipment temperature within food safety tolerances. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safety limits; logged for `store_id = 3` (`out_of_range_count = 1`). | No |
| `MISSED` | Scheduled sanitation interval lapsed without entry. | No |

## Reporting Caveats

- The dedicated `temperature_excursions` table contains 0 rows; out-of-range analysis must query raw `temperature_readings` (1,537 rows).
- Only `store_id = 3` logged an out-of-range temperature event (`out_of_range_count = 1`); Store s01 logged zero out-of-range readings.
- The `corrective_actions` table contains 0 rows despite the single breach and the 3 inspection findings from 2026-08-11.
- Health inspections data contains 1 audit on 2026-08-10 10:00:00 across the entire chain.