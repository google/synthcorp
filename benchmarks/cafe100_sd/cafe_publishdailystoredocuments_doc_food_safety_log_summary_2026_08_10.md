# Food Safety Log Summary — 2026-08-10 15:30:00

Store state as of 2026-08-10 15:30:00: 15 `equipment` rows, 80 `temperature_readings` rows, 20 `sanitation_checks` rows (2026-08-01 to 2026-08-10), and 1 `health_inspections` row (2026-08-10) with 3 `inspection_findings`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One `temperature_readings` row (`reading_id`, `equipment_id`, `reading_ts`, `temperature_f`, `within_range`). |
| Sanitation Check | One `sanitation_checks` row; aggregated per equipment as `passed_sanitation_checks` and `failed_sanitation_checks`. |
| Out-of-Range Event | Any `temperature_readings` record where `within_range = 0`. |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)`. Across `reading_id` 73–80 on 2026-08-10, compliance is 8 / 8 (100%).
- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `within_range = 0`. For `reading_id` 73–80, out-of-range count is 0 (observed `temperature_f` spans 35.0 to 40.0).
- **Sanitation Pass Rate** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)` per `equipment_id`. All 4 monitored units stand at 2 / 2 (100%).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe operating threshold (8 of 8 rows in `reading_id` 73–80). | Yes |
| `within_range = 0` | `temperature_f` out of range; requires explicit citation (0 rows in `reading_id` 73–80). | No |

## 4. Logged Readings (2026-08-10, `reading_id` 73–80)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 73 | 8 | Under-Counter Refrigerator 2 | 2026-08-10 14:39:41 | 40.0 | 1 | 2 | 0 |
| 74 | 10 | Walk-in Refrigerator | 2026-08-10 14:29:37 | 36.5 | 1 | 2 | 0 |
| 75 | 8 | Under-Counter Refrigerator 2 | 2026-08-10 14:56:02 | 37.5 | 1 | 2 | 0 |
| 76 | 7 | Under-Counter Refrigerator 1 | 2026-08-10 14:31:05 | 36.5 | 1 | 2 | 0 |
| 77 | 9 | Pastry Display Case | 2026-08-10 14:27:29 | 35.5 | 1 | 2 | 0 |
| 78 | 9 | Pastry Display Case | 2026-08-10 14:49:35 | 35.5 | 1 | 2 | 0 |
| 79 | 7 | Under-Counter Refrigerator 1 | 2026-08-10 14:29:33 | 36.0 | 1 | 2 | 0 |
| 80 | 10 | Walk-in Refrigerator | 2026-08-10 14:00:07 | 35.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- Zero out-of-range readings (`within_range = 0`) occurred in `reading_id` 73–80; no equipment exceptions exist to cite.
- `reading_id` is not strictly chronological (`reading_id = 80` is recorded at `2026-08-10 14:00:07`, earlier than `reading_id = 73` at `2026-08-10 14:39:41`); always order queries by `reading_ts`.
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are equipment-level totals repeated on each reading row; do not sum them across `reading_id`.