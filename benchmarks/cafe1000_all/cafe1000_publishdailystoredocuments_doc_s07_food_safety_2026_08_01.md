# Store Food Safety Log & Monitoring Reference

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled temperature monitoring for cold holding storage units. |
| Hot Holding Log | Scheduled temperature monitoring for heated food staging units. |
| Sanitation Check | Documented operational cleaning and sanitizing checklist audit. |
| Out of Range | Logged temperature reading exceeding food safety control limits. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Readings** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Cites store 1 (`out_of_range_count` = 1) and store 4 (`out_of_range_count` = 1).
- **Sanitation Check Total** = COUNT(`sanitation_checks.id`) WHERE `check_date = '2026-08-01'`; exactly 16 completed checks recorded across equipment.
- **Refrigeration Limit** = `temperature_readings.temperature` <= 41.0°F.
- **Hot Holding Limit** = `temperature_readings.temperature` >= 135.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged | Yes |
| `IN_RANGE` | Equipment reading within safe holding temperature range | Yes |
| `OUT_OF_RANGE` | Equipment reading breaches critical holding limits | Yes |

## 4. Reporting Caveats

- As of 2026-08-01 15:30:00, database records contain 64 `temperature_readings` and 16 completed `sanitation_checks`.
- `view_food_safety_log_summary_2026_08_01` returns 2 rows: `store_id` 1 (1 out-of-range) and `store_id` 4 (1 out-of-range); Store s07 has zero out-of-range temperature readings.
- The `temperature_excursions` table contains 0 rows; monitoring flags derive directly from `iot_alerts` (2 rows) and log summary views.