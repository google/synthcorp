# Food Safety Log Summary — 2026-08-06 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | A row in `temperature_readings` (48 total rows) capturing `temperature_f` and `within_range` at `reading_ts`. |
| Sanitation Check | A row in `sanitation_checks` (12 total rows, window 2026-08-01 to 2026-08-06); joined to equipment summaries as `passed_sanitation_checks` and `failed_sanitation_checks`. |
| Monitored Refrigeration | The 4 active cooling units out of 15 `equipment` rows (commissioned 2026-05-03): `equipment_id` 7, 8, 9, and 10. |

## 2. Metrics & Thresholds

- **Out-of-Range Excursion Count** = `COUNT(reading_id)` WHERE `within_range = 0`. For the 2026-08-06 14:04:52 to 14:53:50 window (`reading_id` 41–48), this count is **0** (all 8 readings recorded `within_range = 1`).
- **Batch Mean Temperature** = `AVG(temperature_f)` across the 8 afternoon readings = **37.69°F** (min 36.5°F, max 39.0°F).
- **Sanitation Pass Rate** = `SUM(passed_sanitation_checks) / (SUM(passed_sanitation_checks) + SUM(failed_sanitation_checks))`. Each monitored unit has 2 passed checks and 0 failed checks (100% pass rate).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` is within safe cold-holding limits (8 of 8 afternoon readings). | Yes |
| `within_range = 0` | Out-of-range temperature excursion requiring citation (0 readings in `reading_id` 41–48). | No |

## 4. Afternoon Log Summary (`reading_id` 41–48)

No readings occurred with `within_range = 0`. All logged events:

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | Passed / Failed Sanitation |
| --- | --- | --- | --- | --- | --- | --- |
| 41 | 9 | Pastry Display Case | 2026-08-06 14:34:28 | 39.0 | 1 | 2 / 0 |
| 42 | 8 | Under-Counter Refrigerator 2 | 2026-08-06 14:28:29 | 36.5 | 1 | 2 / 0 |
| 43 | 10 | Walk-in Refrigerator | 2026-08-06 14:13:51 | 38.0 | 1 | 2 / 0 |
| 44 | 7 | Under-Counter Refrigerator 1 | 2026-08-06 14:04:52 | 37.5 | 1 | 2 / 0 |
| 45 | 8 | Under-Counter Refrigerator 2 | 2026-08-06 14:53:50 | 38.0 | 1 | 2 / 0 |
| 46 | 9 | Pastry Display Case | 2026-08-06 14:42:32 | 38.0 | 1 | 2 / 0 |
| 47 | 10 | Walk-in Refrigerator | 2026-08-06 14:09:31 | 37.5 | 1 | 2 / 0 |
| 48 | 7 | Under-Counter Refrigerator 1 | 2026-08-06 14:37:21 | 37.0 | 1 | 2 / 0 |

## 5. Reporting Caveats

- `reading_id` sequences (41–48) are not strictly chronological by `reading_ts` (e.g., `reading_id` 44 at 14:04:52 precedes `reading_id` 41 at 14:34:28); always order by `reading_ts`.
- `passed_sanitation_checks` (2 per unit) reflects cumulative equipment-level checks from `sanitation_checks` (12 total rows), not per-reading events; summing across `reading_id` 41–48 double-counts sanitation totals.
- `health_inspections` (0 rows) and `inspection_findings` (0 rows) contain no external audit records through 2026-08-06 15:30:00.