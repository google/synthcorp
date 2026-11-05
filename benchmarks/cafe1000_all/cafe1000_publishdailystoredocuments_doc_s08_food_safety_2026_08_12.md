# Store s08 Food Safety Log Summary

Operational reference for refrigeration, hot holding monitoring, and sanitation checks across stores, covering 768 `temperature_readings` and 192 `sanitation_checks` between 2026-08-01 and 2026-08-12.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A logged `temperature_readings` record falling outside safe holding thresholds. |
| Sanitation Check | A mandatory hygiene inspection in `sanitation_checks` verifying station sanitation. |
| Refrigeration Unit | Cold storage equipment tracked under `equipment` required to hold below 41°F. |
| Hot Holding Unit | Food warmer equipment tracked under `equipment` required to hold above 135°F. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Compliance Threshold**: `temperature_readings.reading_value` ≤ 41.0°F for refrigeration equipment; readings > 41.0°F flag as out of range.
- **Hot Holding Compliance Threshold**: `temperature_readings.reading_value` ≥ 135.0°F for hot holding equipment; readings < 135.0°F flag as out of range.
- **Out of Range Count**: SUM of excursions per unit where reading is outside safe boundaries. Stores 1, 2, 4, and 7 each recorded exactly 1 out-of-range event (`[{store_id: 1, count: 1}, {store_id: 2, count: 1}, {store_id: 4, count: 1}, {store_id: 7, count: 1}]`). Store s08 recorded 0 out-of-range events.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks.check_id`) completed ÷ scheduled checks; baseline across 20 stores totals 192 completed logs.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off | Yes |
| `IN_RANGE` | Temperature reading within legal food safety limits | Yes |
| `OUT_OF_RANGE` | Reading breach triggering inspection/corrective workflow | No |
| `PENDING` | Check scheduled but not yet recorded | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` tables contain 0 rows; excursion workflows currently exist solely within `temperature_readings` and view summaries.
- Store s08 pos ticket data is complete (`pos_s08_tickets`: 972 rows, $9,614.75), but sanitation logs are captured at the store level in `sanitation_checks` (192 total rows network-wide).
- On 2026-08-07, `view_food_safety_log_summary_2026_08_07` returned 0 rows due to daily view aggregation schedules, despite base logging occurring.
- Single health inspection logged network-wide occurred on 2026-08-10 10:00:00 with 3 `inspection_findings` on 2026-08-11.