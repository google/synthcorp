# Store s06 Food Safety Log Summary

Operational reference for store s06 refrigeration, hot holding, and sanitation audit queries across the 2026-08-01 to 2026-08-15 simulation window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Chilled storage monitored at or below 41°F in `temperature_readings`. |
| Hot Holding | Heated display and staging equipment maintained at or above 135°F. |
| Sanitation Check | Scheduled hygiene and station cleaning task logged in `sanitation_checks`. |
| Excursion | Reading outside critical operational limits requiring logging in `temperature_excursions`. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Excursion** = `temp_f` > 41.0 from `temperature_readings` for refrigeration equipment.
- **Hot Holding Excursion** = `temp_f` < 135.0 from `temperature_readings` for warming equipment.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ total required tasks in `sanitation_checks`.
- **Logged Excursions Count** = COUNT(`excursion_id`) in `temperature_excursions`; current database state contains 0 rows across all units.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Task verified and signed off within shift window. | Yes |
| `IN_PROGRESS` | Sanitation routine underway; pending sign-off. | No |
| `MISSED` | Required inspection window lapsed without submission. | No |
| `FLAGGED` | Temperature reading out of range; requires corrective review. | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows network-wide; out-of-range events do not generate excursion table entries.
- Daily food safety views (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- The company database logs 960 total `temperature_readings` and 240 `sanitation_checks` between 2026-08-01 and 2026-08-15.
- `ops_mart_food_safety_daily` aggregates exist exclusively for the 2026-08-12 through 2026-08-14 reporting interval (38 total rows).