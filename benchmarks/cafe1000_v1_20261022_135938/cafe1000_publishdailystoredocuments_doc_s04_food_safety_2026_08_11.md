# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A `temperature_readings` record exceeding equipment safety thresholds. |
| Sanitation Check | Scheduled store sanitization entry in `sanitation_checks`. |
| Cold Holding | Refrigeration equipment calibrated to maintain internal temperatures ≤ 40°F. |
| Hot Holding | Equipment maintaining prepared hot food or water supplies at ≥ 140°F. |

## Metrics and Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) WHERE `store_id = 1` AND `is_out_of_range = 1`; equals 1 for store_id 1.
- **Sanitation Completion Rate** = COUNT(`check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`check_id`) from `sanitation_checks` (176 total rows chain-wide).
- **Cold Holding Excursion** = `temp_reading` > 40.0°F logged in `temperature_readings` (704 total readings system-wide).
- **Hot Holding Excursion** = `temp_reading` < 140.0°F logged in `temperature_readings`.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Temperature reading meets verified holding tolerance. | Yes |
| `FAIL` | Reading exceeds boundary (`out_of_range_count` increment). | No |
| `COMPLETED` | Daily sanitation inspection logged and signed off. | Yes |
| `MISSED` | Required sanitation interval elapsed with no log entry. | No |

## Reporting Caveats

- Store s04 (`store_id = 1`) records exactly 1 temperature reading out of range (`out_of_range_count = 1`).
- `view_food_safety_log_summary_2026_08_07` has 0 rows; daily summaries for 2026-08-07 must be aggregated directly from `sanitation_checks` and `temperature_readings`.
- System-wide logging between 2026-08-01 and 2026-08-11 totals 176 `sanitation_checks` and 704 `temperature_readings`.
- One inspection occurs in `health_inspections` on 2026-08-10 10:00:00, with 3 `inspection_findings` recorded on 2026-08-11.