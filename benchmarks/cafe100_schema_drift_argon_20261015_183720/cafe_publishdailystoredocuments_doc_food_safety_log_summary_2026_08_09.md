# Food Safety Log Summary — 2026-08-09 15:30:00

System-wide totals as of 2026-08-09 15:30:00: 15 `equipment` rows, 72 `temperature_readings` rows, 18 `sanitation_checks` rows (window 2026-08-01 to 2026-08-09), and 0 `health_inspections` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Monitored Refrigeration Unit | Cold-holding asset in `equipment` (`equipment_id` IN (7, 8, 9, 10)). |
| Temperature Log Entry | One row in `temperature_readings` recording `temperature_f` at `reading_ts`. |
| Out-of-Range Excursion | Any `temperature_readings` row where `within_range = 0`. |
| Associated Sanitation Tally | Cumulative `passed_sanitation_checks` and `failed_sanitation_checks` paired per equipment on the summary view. |

## 2. Metrics & Thresholds

- **Safe Cold-Holding Threshold**: `temperature_f` <= 40.0°F sets `within_range = 1`; `temperature_f` > 40.0°F sets `within_range = 0`.
- **Window Compliance Rate** = `SUM(within_range) / COUNT(reading_id)`. For `reading_id` 65 through 72 (2026-08-09 14:05:16 to 14:52:38), rate is 8 / 8 (100.0%).
- **Out-of-Range Citations (`within_range = 0`)**: 0 rows recorded in the 2026-08-09 window (`reading_id` 65–72). No equipment excursions to cite.
- **Sanitation Pass Ratio** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. All 4 monitored units stand at 2 passed and 0 failed (100.0%).

## 3. Status & Equipment Encodings

| Stored Value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe threshold (35.5°F–40.0°F observed). | Yes |
| `within_range = 0` | Out-of-range excursion requiring citation (0 rows in window). | No |
| `failed_sanitation_checks = 0` | Zero failed checks in `sanitation_checks` for the unit. | Yes |

## 4. Logged Readings (2026-08-09 14:05:16 – 14:52:38)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | Passed / Failed Sanitation |
| --- | --- | --- | --- | --- | --- | --- |
| 70 | 7 | Under-Counter Refrigerator 1 | 2026-08-09 14:05:16 | 35.5 | 1 | 2 / 0 |
| 68 | 7 | Under-Counter Refrigerator 1 | 2026-08-09 14:37:20 | 38.0 | 1 | 2 / 0 |
| 67 | 8 | Under-Counter Refrigerator 2 | 2026-08-09 14:07:19 | 40.0 | 1 | 2 / 0 |
| 65 | 8 | Under-Counter Refrigerator 2 | 2026-08-09 14:40:20 | 40.0 | 1 | 2 / 0 |
| 72 | 9 | Pastry Display Case | 2026-08-09 14:06:06 | 35.5 | 1 | 2 / 0 |
| 69 | 9 | Pastry Display Case | 2026-08-09 14:52:38 | 38.0 | 1 | 2 / 0 |
| 66 | 10 | Walk-in Refrigerator | 2026-08-09 14:20:43 | 38.5 | 1 | 2 / 0 |
| 71 | 10 | Walk-in Refrigerator | 2026-08-09 14:44:55 | 38.5 | 1 | 2 / 0 |

## 5. Reporting Caveats

- `reading_id` values (65–72) are not ordered by `reading_ts`; sort explicitly by `reading_ts` for chronological analysis.
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are equipment-level aggregates joined onto each reading row; summing across the 8 rows inflates the count to 16.
- Only 4 of the 15 `equipment` rows record temperature readings in this log.