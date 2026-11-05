# Food Safety Log Summary — 2026-08-01 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One `temperature_readings` row (`reading_id` 1–8) paired with an `equipment` record via `equipment_id`. |
| Monitored Refrigeration Unit | The 4 active cooling units (`equipment_id` 7, 8, 9, 10) out of 15 total `equipment` rows (commissioned 2026-05-03). |
| Sanitation Check | Store-wide daily hygiene verification in `sanitation_checks` (2 rows on 2026-08-01: 2 passed, 0 failed). |
| Out-of-Range Excursion | Any `temperature_readings` record where `within_range = 0`. |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. On 2026-08-01, 8 / 8 = 100.0% across `36.0`°F to `39.0`°F (mean `37.25`°F).
- **Out-of-Range Excursion Count** = `COUNT(reading_id)` WHERE `within_range = 0`. Current count is 0; no equipment timestamps violated thresholds.
- **Sanitation Pass Rate** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. On 2026-08-01, 2 / (2 + 0) = 100.0%.

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `within_range = 1` | Temperature inside safe operating band (8 rows). | Yes |
| `within_range = 0` | Out-of-range temperature excursion (0 rows). | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 2 at `14:01:29` -> `37.5`°F; `reading_id` 8 at `14:42:22` -> `38.0`°F). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 6 at `14:42:41` -> `36.5`°F; `reading_id` 7 at `14:43:59` -> `36.0`°F). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 4 at `14:52:57` -> `36.0`°F; `reading_id` 3 at `14:53:47` -> `39.0`°F). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 5 at `14:19:26` -> `38.0`°F; `reading_id` 1 at `14:23:35` -> `37.0`°F). | Yes |

## 4. Reporting Caveats

- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are store-level daily totals joined onto each of the 8 `temperature_readings` rows; summing them across rows inflates `sanitation_checks` 8x (to 16 instead of 2).
- `reading_id` is not chronological: `reading_id = 1` (`14:23:35`) was recorded after `reading_id = 2` (`14:01:29`) and `reading_id = 5` (`14:19:26`). Order by `reading_ts`.
- 11 of the 15 `equipment` rows have no `temperature_readings` rows; `LEFT JOIN` from `equipment` is required to audit unmonitored assets.
- `health_inspections`, `inspection_findings`, `incident_reports`, `maintenance_work_orders`, and `water_filter_changes` have 0 rows on 2026-08-01.