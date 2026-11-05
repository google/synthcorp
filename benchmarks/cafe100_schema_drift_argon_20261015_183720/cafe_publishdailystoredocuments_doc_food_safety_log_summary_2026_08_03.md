# Food Safety Log Summary — 2026-08-03 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One row in `temperature_readings` (24 total rows across the operational window; 8 rows in the 2026-08-03 afternoon batch). |
| Sanitation Check | One row in `sanitation_checks` (6 total rows from 2026-08-01 to 2026-08-03). |
| Monitored Cold Unit | Subset of the 15 `equipment` rows (commissioned 2026-05-03) tracked for thermal compliance (`equipment_id` IN (7, 8, 9, 10)). |

## 2. Metrics & Thresholds

- **Thermal Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. For `reading_id` 17 through 24 on 2026-08-03, compliance is 8 / 8 (100%), with `temperature_f` ranging from 36.5°F to 39.5°F.
- **Out-of-Range Exceptions** = Rows where `within_range = 0`. Zero (0) readings were out of range in the 2026-08-03 14:01:03 to 14:54:09 window; no equipment triggered a `within_range = 0` exception.
- **Sanitation Pass Ratio** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. Every monitored unit recorded 2 passed checks and 0 failed checks.

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe threshold (36.5°F–39.5°F observed). | Yes |
| `within_range = 0` | Out-of-range temperature exception (0 instances on 2026-08-03). | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` | Yes |
| `equipment_id = 9` | `Pastry Display Case` | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` | Yes |

## 4. Logged Readings (2026-08-03)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 17 | 8 | Under-Counter Refrigerator 2 | 2026-08-03 14:35:56 | 37.5 | 1 | 2 | 0 |
| 18 | 10 | Walk-in Refrigerator | 2026-08-03 14:20:27 | 37.5 | 1 | 2 | 0 |
| 19 | 9 | Pastry Display Case | 2026-08-03 14:41:18 | 36.5 | 1 | 2 | 0 |
| 20 | 10 | Walk-in Refrigerator | 2026-08-03 14:33:55 | 37.5 | 1 | 2 | 0 |
| 21 | 8 | Under-Counter Refrigerator 2 | 2026-08-03 14:01:03 | 37.5 | 1 | 2 | 0 |
| 22 | 9 | Pastry Display Case | 2026-08-03 14:14:45 | 39.5 | 1 | 2 | 0 |
| 23 | 7 | Under-Counter Refrigerator 1 | 2026-08-03 14:41:17 | 39.5 | 1 | 2 | 0 |
| 24 | 7 | Under-Counter Refrigerator 1 | 2026-08-03 14:54:09 | 38.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- `reading_id` sequences do not strictly follow `reading_ts` chronological order (e.g., `reading_id = 21` at `14:01:03` was inserted after `reading_id = 17` at `14:35:56`); always order by `reading_ts`.
- In joined summary views, `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) reflect equipment-level aggregates across `sanitation_checks` (6 total rows); do not sum them across multiple `temperature_readings` rows for the same `equipment_id`.
- `health_inspections`, `inspection_findings`, `incident_reports`, and `maintenance_work_orders` all contain 0 rows as of 2026-08-03 15:30:00.