# Store Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring maintained at or below 41.0°F. |
| Hot Holding | Heated storage monitoring maintained at or above 135.0°F. |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks`. |
| Out of Range | Temperature observation breaching operational thresholds for equipment. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`; store_id 5 logged `out_of_range_count = 1`.
- **Cold Holding Threshold** = `temperature <= 41.0` (°F) read from `temperature_readings.temperature`.
- **Hot Holding Threshold** = `temperature >= 135.0` (°F) read from `temperature_readings.temperature`.
- **Sanitation Completion Count** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` across `sanitation_checks` (32 rows total from 2026-08-01 to 2026-08-02).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `MISSED` | Required sanitation cycle elapsed without execution. | No |
| `IN_RANGE` | Equipment reading within holding bounds. | Yes |
| `OUT_OF_RANGE` | Excursion beyond safe holding limit. | No |

## 4. Reporting Caveats

- Store_id 5 holds 1 out-of-range temperature log (`out_of_range_count = 1`), whereas Store s01 recorded zero out-of-range readings across 2026-08-01 and 2026-08-02.
- The `temperature_excursions` and `corrective_actions` tables contain 0 rows; isolated reading excursions do not trigger formal excursion rows without persistence.
- Daily summaries rely on `view_food_safety_log_summary_2026_08_01` (2 rows) and `view_food_safety_log_summary_2026_08_02` (1 rows) rather than real-time streams.
- Database contains 128 total `temperature_readings` and 32 `sanitation_checks` mapped across 120 tracked equipment units.