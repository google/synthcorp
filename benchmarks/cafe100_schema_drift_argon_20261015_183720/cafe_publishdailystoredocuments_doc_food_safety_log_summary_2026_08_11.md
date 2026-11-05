# Food Safety Log Summary — 2026-08-11 15:30:00

Store-wide database state as of `2026-08-11 15:30:00`: 88 `temperature_readings`, 22 `sanitation_checks` (`2026-08-01` to `2026-08-11`), 15 `equipment` units (`2026-05-03`), 1 `health_inspections` (`2026-08-10`), and 3 `inspection_findings` (`2026-08-11`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Log | One `temperature_readings` row (`reading_id` 1–88) linking `equipment_id` to `temperature_f` at `reading_ts`. |
| Sanitation Check | Records in `sanitation_checks` (22 total rows) aggregated per equipment unit as `passed_sanitation_checks` and `failed_sanitation_checks`. |
| Monitored Cold Unit | Four refrigeration assets in `equipment`: `equipment_id` 7, 8, 9, and 10. |
| Out-of-Range Event | Any `temperature_readings` row where `within_range = 0`. |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. For `reading_id` 81–88 on `2026-08-11`, compliance is 1.00 (8 of 8 readings between `36.0` and `38.0` `temperature_f`).
- **Out-of-Range Citations (`within_range = 0`)** = `COUNT(reading_id) WHERE within_range = 0`. Zero (0) out-of-range readings occurred in the `2026-08-11` window (`14:03:41` to `14:55:04`); no equipment failed temperature thresholds.
- **Sanitation Pass Ratio** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. Every monitored unit recorded `2` passed and `0` failed checks.

## 3. Status Encodings

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within food-safety threshold (`36.0`–`38.0` °F observed). | Yes |
| `within_range = 0` | Out-of-range temperature excursion requiring citation. | No |
| `failed_sanitation_checks = 0` | All sanitation checks passed for the unit (`passed_sanitation_checks = 2`). | Yes |

## 4. Logged Readings (`2026-08-11` Window)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 81 | 7 | Under-Counter Refrigerator 1 | `2026-08-11 14:44:51` | 37.0 | 1 | 2 | 0 |
| 82 | 8 | Under-Counter Refrigerator 2 | `2026-08-11 14:36:26` | 37.5 | 1 | 2 | 0 |
| 83 | 10 | Walk-in Refrigerator | `2026-08-11 14:13:32` | 37.0 | 1 | 2 | 0 |
| 84 | 10 | Walk-in Refrigerator | `2026-08-11 14:47:41` | 37.0 | 1 | 2 | 0 |
| 85 | 9 | Pastry Display Case | `2026-08-11 14:22:54` | 37.0 | 1 | 2 | 0 |
| 86 | 7 | Under-Counter Refrigerator 1 | `2026-08-11 14:33:55` | 36.0 | 1 | 2 | 0 |
| 87 | 9 | Pastry Display Case | `2026-08-11 14:03:41` | 37.5 | 1 | 2 | 0 |
| 88 | 8 | Under-Counter Refrigerator 2 | `2026-08-11 14:55:04` | 38.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- `reading_id` sequence is not chronological (e.g., `reading_id` 87 at `14:03:41` precedes `reading_id` 81 at `14:44:51`); always order by `reading_ts`.
- `passed_sanitation_checks` (2) repeats on every `temperature_readings` row for the same `equipment_id`; deduplicate by `equipment_id` before summing.
- Only 4 of the 15 rows in `equipment` log to `temperature_readings`.