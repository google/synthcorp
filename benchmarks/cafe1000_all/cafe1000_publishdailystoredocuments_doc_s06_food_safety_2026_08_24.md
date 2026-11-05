# Store s06 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitored to hold inventory at or below 41°F. |
| Hot Holding | Heating units monitored to maintain safe holding temperature at or above 135°F. |
| Out of Range | Temperature log registering outside acceptable critical thresholds. |
| Sanitation Check | Scheduled shift cleaning and chemical sanitization verification. |

## Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 3` AND `is_out_of_range = 1`. Reads `temperature_readings`; store s06 (`store_id` = 3) logged exactly 1 out-of-range reading across 1,537 system records.
- **Refrigeration Limit** = Evaluates `temp_f` in `temperature_readings`; flagged when `temp_f > 41.0`.
- **Hot Holding Limit** = Evaluates `temp_f` in `temperature_readings`; flagged when `temp_f < 135.0`.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks` divided by total scheduled checks (384 checks recorded chain-wide).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `PASS` | Temperature reading within defined holding tolerances. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits (store_id 3 count = 1). | Yes |
| `COMPLETED` | Sanitation protocol verified and logged (384 total rows). | Yes |
| `MISSED` | Required check not completed during the operational shift window. | No |

## Reporting Caveats

- Store s06 maps directly to `store_id = 3`; filter on `store_id = 3` to isolate its single out-of-range reading.
- Active logging spans 2026-08-01 through 2026-08-24 across 1,537 `temperature_readings` and 384 `sanitation_checks`.
- Dedicated event tables `temperature_excursions` and `corrective_actions` contain 0 rows; all excursion tracking relies on `temperature_readings`.
- Shift safety marts (`ops_mart_food_safety_daily`: 140 rows) only populate from 2026-08-12 to 2026-08-23; prior August logs must query the daily `view_food_safety_log_summary_*` views.