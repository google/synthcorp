# Store s08 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled chilling unit log stored in `temperature_readings`; mandated safe band is ≤ 41°F. |
| Hot Holding Log | Heat preservation record stored in `temperature_readings`; mandated safe band is ≥ 135°F. |
| Sanitation Check | Routine clean-and-sanitize inspection logged in `sanitation_checks`. |
| Temperature Excursion | A breach where equipment reading exceeds safe thresholds; writes to `temperature_excursions`. |

## Metrics and Thresholds

- **Refrigeration Compliance Rate** = COUNT(`reading_id`) WHERE `temp_f` ≤ 41.0 ÷ total refrigeration readings from `temperature_readings`.
- **Hot Holding Compliance Rate** = COUNT(`reading_id`) WHERE `temp_f` ≥ 135.0 ÷ total hot holding readings from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks in `sanitation_checks`.
- **Excursion Incident Count** = COUNT(`excursion_id`) from `temperature_excursions`; ground truth records 0 excursions across 448 readings.

## Status Encodings

| Stored Value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check verified and submitted within shift | Yes |
| `PENDING` | Check opened but awaiting inspection sign-off | No |
| `MISSED` | Shift passed without completed sanitation record | No |
| `PASS` | Temperature observed within operational safety bounds | Yes |
| `FAIL` | Temperature observed out of range; requires corrective action | No |

## Reporting Caveats

- `temperature_excursions` has 0 rows and `corrective_actions` has 0 rows; no out-of-range events were escalated between 2026-08-01 and 2026-08-07 despite 448 network readings.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows at simulation timestamp 2026-08-07 15:30:00 because daily rollups execute overnight.
- Total network sanitation records stand at 112 rows for 2026-08-01 through 2026-08-07 (averaging 2 completed checks per store per day).
- All store logs must be partitioned using timezone `America/Los_Angeles` rather than UTC to match store operating days.