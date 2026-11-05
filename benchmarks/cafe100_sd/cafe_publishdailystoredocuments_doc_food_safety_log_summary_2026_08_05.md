# Food Safety Log Summary — 2026-08-05 15:30:00

Store-wide food safety database state through 2026-08-05 15:30:00: 15 `equipment` units, 40 `temperature_readings` rows, and 10 `sanitation_checks` rows (window 2026-08-01 to 2026-08-05).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Log | One row in `temperature_readings`, identified by `reading_id` and linked to `equipment` via `equipment_id`. |
| Monitored Cold Unit | Refrigeration assets tracked on 2026-08-05 (`equipment_id` IN (7, 8, 9, 10)). |
| Out-of-Range Excursion | Any `temperature_readings` record where `within_range = 0`. |
| Sanitation Audit | Shift-level check in `sanitation_checks` aggregated into `passed_sanitation_checks` and `failed_sanitation_checks`. |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` across `temperature_readings`. For the 8 readings logged on 2026-08-05 (`reading_id` 33 to 40), compliance is 1.00 (8/8).
- **Daily Sanitation Pass Count** = `passed_sanitation_checks` per `equipment_id` on 2026-08-05 (2 passed, 0 failed across all monitored units).
- **Excursion Count** = `COUNT(reading_id)` WHERE `within_range = 0`. On 2026-08-05, 0 excursions occurred (`temperature_f` ranged from 35.0°F to 38.5°F).

## 3. Encodings & Monitored Equipment Log (2026-08-05)

| Stored value (`within_range`) | Meaning | Counts as Compliant |
| --- | --- | --- |
| `1` | Temperature within safe operating bounds (8 readings on 2026-08-05). | Yes |
| `0` | Out-of-range temperature excursion (0 readings on 2026-08-05). | No |

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 33 | 10 | Walk-in Refrigerator | 2026-08-05 14:35:16 | 38.5 | 1 | 2 | 0 |
| 34 | 7 | Under-Counter Refrigerator 1 | 2026-08-05 14:47:28 | 38.5 | 1 | 2 | 0 |
| 35 | 10 | Walk-in Refrigerator | 2026-08-05 14:14:52 | 37.0 | 1 | 2 | 0 |
| 36 | 8 | Under-Counter Refrigerator 2 | 2026-08-05 14:33:10 | 37.5 | 1 | 2 | 0 |
| 37 | 8 | Under-Counter Refrigerator 2 | 2026-08-05 14:58:21 | 38.0 | 1 | 2 | 0 |
| 38 | 9 | Pastry Display Case | 2026-08-05 14:27:50 | 37.5 | 1 | 2 | 0 |
| 39 | 7 | Under-Counter Refrigerator 1 | 2026-08-05 14:36:39 | 37.5 | 1 | 2 | 0 |
| 40 | 9 | Pastry Display Case | 2026-08-05 14:46:51 | 35.0 | 1 | 2 | 0 |

## 4. Reporting Caveats

- **Out-of-Range Citations**: Zero `temperature_readings` rows recorded `within_range = 0` on 2026-08-05; no equipment excursions exist to cite.
- **Idempotent Sanitation Joins**: `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) reflect daily totals joined to each reading; do not sum them across multiple readings for the same `equipment_id`.
- **Equipment Coverage**: Only 4 of the 15 rows in `equipment` (`equipment_id` 7, 8, 9, 10) record temperature logs; the remaining 11 are non-refrigerated assets.
- **Related Compliance Tables**: `health_inspections`, `inspection_findings`, and `water_filter_changes` have 0 rows; `incident_reports` has 2 rows and `maintenance_work_orders` has 1 row.