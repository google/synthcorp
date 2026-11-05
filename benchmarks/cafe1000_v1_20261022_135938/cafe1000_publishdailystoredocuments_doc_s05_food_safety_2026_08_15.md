# Store s05 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated equipment storage tracked in `temperature_readings`; target ≤ 41°F. |
| Hot Holding | Heated equipment storage tracked in `temperature_readings`; target ≥ 135°F. |
| Sanitation Check | Scheduled facility sanitation verification recorded in `sanitation_checks`. |
| Excursion | Out-of-tolerance temperature event; tracked via views as `temperature_excursions` has 0 rows. |

## Metrics and Thresholds

- **Cold Holding Threshold** = `temp_f` ≤ 41.0 from `temperature_readings`. Values > 41.0 flag out of range.
- **Hot Holding Threshold** = `temp_f` ≥ 135.0 from `temperature_readings`. Values < 135.0 flag out of range.
- **Sanitation Check Completion** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` from `sanitation_checks`.
- **Excursion Incident Rate** = COUNT(`reading_id`) WHERE `is_excursion = 1` ÷ COUNT(`reading_id`) from `temperature_readings`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified | Yes |
| `IN_RANGE` | Logged temperature within holding parameters | Yes |
| `OUT_OF_RANGE` | Reading breaches threshold criteria | No |

## Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range events must be queried from `temperature_readings` (960 rows total across all stores) or the daily views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_15`.
- Table `corrective_actions` contains 0 rows; do not join for post-excursion action logs.
- Across all locations, `sanitation_checks` contains 240 rows covering the operational window 2026-08-01 to 2026-08-15; query filtering for store `s05` requires scoping by equipment or location mapping.
- Food safety summary views for dates 2026-08-07, 2026-08-13, and 2026-08-15 report 0 rows.