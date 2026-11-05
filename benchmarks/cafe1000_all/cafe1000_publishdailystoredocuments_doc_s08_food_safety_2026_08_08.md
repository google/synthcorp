# Store s08 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature observation outside safe thresholds for cold or hot holding. |
| Refrigeration Log | Cold storage unit monitoring record stored in `temperature_readings`. |
| Hot Holding Log | Heated holding equipment monitoring entry stored in `temperature_readings`. |
| Sanitation Check | Periodic hygiene and food contact inspection in `sanitation_checks`. |

## 2. Bespoke Metrics and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) evaluated outside equipment limits in `temperature_readings`.
- **Sanitation Completion Count** = COUNT(`check_id`) logged in `sanitation_checks` (128 completed checks network-wide).
- **Cold Holding Threshold** = Temperature ≤ 41°F recorded in `temperature_readings.temperature`.
- **Hot Holding Threshold** = Temperature ≥ 135°F recorded in `temperature_readings.temperature`.

## 3. Log Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `NORMAL` | Temperature within certified holding band. | Yes |
| `OUT_OF_RANGE` | Equipment reading out of threshold; 1 event in store 8, 1 in store 1. | No |
| `COMPLETED` | Sanitation protocol finalized; 128 total rows logged. | Yes |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events exist only in `temperature_readings` and daily summary views.
- Out-of-range counts are strictly limited to two stores: `store_id = 8` (`out_of_range_count = 1`) and `store_id = 1` (`out_of_range_count = 1`) out of 512 total readings.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows, confirming zero out-of-range temperature records logged across all stores on that date.
- The reporting window covers 2026-08-01 through 2026-08-08 15:30:00 across 128 sanitation checks.