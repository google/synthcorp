# Store s02 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Storage unit monitoring logged in `temperature_readings`. |
| Hot Holding | High-temperature maintenance logging in `temperature_readings`. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks`. |
| Temperature Excursion | Logged reading outside acceptable food safety thresholds. |

## 2. Metrics and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Across 512 total readings, excursions occurred only at `store_id = 1` (1 reading) and `store_id = 8` (1 reading); Store s02 recorded 0 excursions.
- **Cold Holding Threshold** = `temperature_readings.temp_f` must remain ≤ 41.0°F.
- **Hot Holding Threshold** = `temperature_readings.temp_f` must remain ≥ 135.0°F.
- **Sanitation Completion Total** = COUNT(`check_id`) from `sanitation_checks`; exactly 128 completed records from 2026-08-01 to 2026-08-08.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature or sanitation check meets standard. | Yes |
| `EXCURSION` | Out-of-range temperature recorded; flagged for action. | No |
| `MISSED` | Scheduled check not completed during the shift. | No |

## 4. Reporting Caveats

- Store s02 had 0 out-of-range temperature readings; out-of-range events were isolated to `store_id = 1` and `store_id = 8`.
- Network-wide logs contain exactly 512 `temperature_readings` and 128 `sanitation_checks` spanning 2026-08-01 to 2026-08-08.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows, while `view_food_safety_log_summary_2026_08_08` has 2 rows.
- The 120 items in `equipment` anchor to baseline maintenance records dated 2026-07-15.