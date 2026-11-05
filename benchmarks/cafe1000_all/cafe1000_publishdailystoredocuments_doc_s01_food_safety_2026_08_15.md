# Store s01 Food Safety Log Reference

Operational monitoring window: 2026-08-01 to 2026-08-15 across 960 `temperature_readings` and 240 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Unit refrigeration logging stored in `temperature_readings`. |
| Hot Holding | Heated display and storage monitoring stored in `temperature_readings`. |
| Sanitation Check | Scheduled store cleanliness audit logged in `sanitation_checks`. |
| Temperature Excursion | Out-of-range reading event tracked in `temperature_excursions` (0 rows logged). |

## 2. Bespoke Metric Formulas & Thresholds

- **Cold Holding Range**: `reading_value` ≤ 41.0°F from `temperature_readings` where `equipment_type = 'REFRIGERATION'`.
- **Hot Holding Range**: `reading_value` ≥ 135.0°F from `temperature_readings` where `equipment_type = 'HOT_HOLDING'`.
- **Temperature Excursion Rate**: COUNT(`reading_id`) WHERE `is_out_of_range = 1` ÷ COUNT(`reading_id`) from `temperature_readings`.
- **Sanitation Completion Rate**: COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Task execution verified by store staff. | Yes |
| `PENDING` | Task scheduled but not yet completed. | No |
| `MISSED` | Task window elapsed without confirmation. | No |
| `EXCURSION` | Reading outside critical regulatory limits. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; evaluate out-of-range occurrences directly using `temperature_readings` or daily snapshot views.
- Views `view_food_safety_log_summary_*` contain 0 rows for dates 2026-08-07, 2026-08-13, and 2026-08-15.
- Store s01 operates in timezone `America/Los_Angeles`; convert UTC timestamps before joining to `dim_date`.
- A single health inspection on 2026-08-10 10:00:00 generated 3 rows in `inspection_findings` on 2026-08-11; do not join directly to `sanitation_checks`.