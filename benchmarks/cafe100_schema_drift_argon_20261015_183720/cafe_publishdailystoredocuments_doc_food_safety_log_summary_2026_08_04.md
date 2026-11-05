# Food Safety Log Summary — 2026-08-04 15:30:00

Store-wide food safety state as of 2026-08-04 15:30:00: 15 `equipment` rows (recorded 2026-05-03), 32 `temperature_readings` rows, and 8 `sanitation_checks` rows across 2026-08-01 to 2026-08-04.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Monitored refrigeration unit | The 4 active cooling assets (`equipment_id` IN (7, 8, 9, 10)) out of 15 total `equipment` rows. |
| Afternoon reading batch | `temperature_readings` (`reading_id` 25 through 32) logged on 2026-08-04 between 14:10:45 and 14:53:23. |
| Out-of-range excursion | Any `temperature_readings` row where `within_range = 0`. |

## 2. Metrics & Thresholds

- **Temperature compliance rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. Target = 1.00; 2026-08-04 afternoon batch (`reading_id` 25–32) ran at 1.00 (8 of 8 readings within range, `temperature_f` spanning 35.0°F to 40.0°F).
- **Out-of-range count** = `COUNT(reading_id)` WHERE `within_range = 0`. For `reading_id` 25–32 on 2026-08-04, out-of-range count is 0.
- **Sanitation pass rate** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. All 2026-08-04 afternoon log rows show 2 passed and 0 failed checks.

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | Temperature inside safe holding threshold (35.0°F–40.0°F observed). 8 rows in batch. | Yes |
| `within_range = 0` | Temperature excursion outside safe threshold. 0 rows in 2026-08-04 batch. | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` | Yes |
| `equipment_id = 9` | `Pastry Display Case` | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` | Yes |

## 4. 2026-08-04 Afternoon Log (`reading_id` 25–32)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 25 | 10 | Walk-in Refrigerator | 2026-08-04 14:18:42 | 37.5 | 1 | 2 | 0 |
| 26 | 8 | Under-Counter Refrigerator 2 | 2026-08-04 14:13:51 | 39.0 | 1 | 2 | 0 |
| 27 | 9 | Pastry Display Case | 2026-08-04 14:25:08 | 38.5 | 1 | 2 | 0 |
| 28 | 7 | Under-Counter Refrigerator 1 | 2026-08-04 14:10:45 | 35.0 | 1 | 2 | 0 |
| 29 | 7 | Under-Counter Refrigerator 1 | 2026-08-04 14:41:39 | 37.5 | 1 | 2 | 0 |
| 30 | 8 | Under-Counter Refrigerator 2 | 2026-08-04 14:21:13 | 36.5 | 1 | 2 | 0 |
| 31 | 9 | Pastry Display Case | 2026-08-04 14:15:21 | 40.0 | 1 | 2 | 0 |
| 32 | 10 | Walk-in Refrigerator | 2026-08-04 14:53:23 | 38.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- Zero rows in the 2026-08-04 batch (`reading_id` 25–32) had `within_range = 0`; queries filtering for `within_range = 0` on 2026-08-04 return an empty set.
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) joined onto each reading reflect cumulative checks across 2026-08-01 to 2026-08-04 (8 `sanitation_checks` rows total, 2 per monitored unit); do not sum them across `temperature_readings` rows.
- `health_inspections`, `inspection_findings`, `maintenance_work_orders`, and `water_filter_changes` have 0 rows as of 2026-08-04 15:30:00.