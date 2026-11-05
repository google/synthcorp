# Food Safety Log Summary — 2026-08-07 15:30:00

Store state as of `2026-08-07 15:30:00`: 15 `equipment` rows, 56 `temperature_readings` rows, and 14 `sanitation_checks` rows (`2026-08-01` to `2026-08-07`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One row in `temperature_readings`, linked to `equipment` via `equipment_id`. |
| Sanitation Check | Daily audit row in `sanitation_checks`; joined by `DATE(reading_ts)` to yield `passed_sanitation_checks` and `failed_sanitation_checks`. |
| Cold-Hold Unit | Refrigeration asset in `equipment` (`equipment_id` IN (7, 8, 9, 10)). |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. For the `2026-08-07` batch (`reading_id` 49–56), compliance is `8 / 8` (100%), with `temperature_f` between `37.0` and `38.5`.
- **Out-of-Range Exceptions** = `COUNT(reading_id)` WHERE `within_range = 0`. Zero (0) out-of-range readings occurred in the `2026-08-07` batch (`reading_id` 49–56).
- **Daily Sanitation Pass Rate** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. On `2026-08-07`, `2` passed and `0` failed (100%).

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe cold-hold threshold (8 of 8 rows on `2026-08-07`). | Yes |
| `within_range = 0` | Out-of-range temperature excursion (0 rows on `2026-08-07`). | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` | N/A |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` | N/A |
| `equipment_id = 9` | `Pastry Display Case` | N/A |
| `equipment_id = 10` | `Walk-in Refrigerator` | N/A |

## 4. Logged Readings (`2026-08-07`)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 49 | 9 | Pastry Display Case | `2026-08-07 14:23:20` | 37.0 | 1 | 2 | 0 |
| 50 | 7 | Under-Counter Refrigerator 1 | `2026-08-07 14:59:14` | 38.0 | 1 | 2 | 0 |
| 51 | 9 | Pastry Display Case | `2026-08-07 14:26:33` | 38.5 | 1 | 2 | 0 |
| 52 | 10 | Walk-in Refrigerator | `2026-08-07 14:18:10` | 37.5 | 1 | 2 | 0 |
| 53 | 7 | Under-Counter Refrigerator 1 | `2026-08-07 14:05:26` | 37.5 | 1 | 2 | 0 |
| 54 | 8 | Under-Counter Refrigerator 2 | `2026-08-07 14:45:13` | 37.5 | 1 | 2 | 0 |
| 55 | 10 | Walk-in Refrigerator | `2026-08-07 14:58:35` | 37.0 | 1 | 2 | 0 |
| 56 | 8 | Under-Counter Refrigerator 2 | `2026-08-07 14:48:55` | 37.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are store-level daily totals repeated across each `reading_id` row; do not `SUM()` them across `temperature_readings`.
- `reading_id` is not strictly chronological (`reading_id = 50` at `14:59:14` precedes `reading_id = 51` at `14:26:33`); order by `reading_ts`.
- `health_inspections` (0 rows), `inspection_findings` (0 rows), and `water_filter_changes` (0 rows) contain no records through `2026-08-07 15:30:00`.