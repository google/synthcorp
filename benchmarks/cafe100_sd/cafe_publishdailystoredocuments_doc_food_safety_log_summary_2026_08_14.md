# Food Safety Log Summary — 2026-08-14 15:30:00

Store-wide food safety state as of `2026-08-14 15:30:00`: 15 total `equipment` rows (commissioned `2026-05-03`), 114 total `temperature_readings` rows, and 28 total `sanitation_checks` rows (`2026-08-01` to `2026-08-14`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Monitored Cold Unit | Refrigeration `equipment` (`equipment_id` IN (7, 8, 9, 10)) subject to scheduled `temperature_readings` and `sanitation_checks`. |
| Afternoon Log Batch | The 8 `temperature_readings` (`reading_id` 107–114) recorded between `2026-08-14 14:10:36` and `2026-08-14 14:57:10`. |
| Out-of-Range Excursion | Any row in `temperature_readings` where `within_range = 0`. |

## 2. Metrics & Thresholds

- **Temperature Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` from `temperature_readings`. For `reading_id` 107–114, compliance is `8 / 8` (100%), with `temperature_f` ranging from `35.5` to `39.0`.
- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `within_range = 0`. Zero (0) out-of-range readings occurred in the `2026-08-14` afternoon batch (`reading_id` 107–114).
- **Unit Sanitation Pass Count** = `passed_sanitation_checks` vs `failed_sanitation_checks` per `equipment_id`. Each of the 4 monitored cold units recorded `2` passed checks and `0` failed checks.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` is within safe cold-holding limits (`35.5`–`39.0` °F observed in batch). | Yes |
| `within_range = 0` | `temperature_f` is outside safe limits; requires immediate citation with `equipment_id`, `equipment_name`, and `reading_ts`. | No |

## 4. Logged Readings (`reading_id` 107–114) & Excursion Citations

**Out-of-Range Citations (`within_range = 0`):** None (0 rows).

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 107 | 9 | Pastry Display Case | `2026-08-14 14:28:36` | 37.0 | 1 | 2 | 0 |
| 108 | 7 | Under-Counter Refrigerator 1 | `2026-08-14 14:24:08` | 39.0 | 1 | 2 | 0 |
| 109 | 10 | Walk-in Refrigerator | `2026-08-14 14:10:36` | 36.0 | 1 | 2 | 0 |
| 110 | 8 | Under-Counter Refrigerator 2 | `2026-08-14 14:57:10` | 39.0 | 1 | 2 | 0 |
| 111 | 10 | Walk-in Refrigerator | `2026-08-14 14:15:30` | 37.5 | 1 | 2 | 0 |
| 112 | 8 | Under-Counter Refrigerator 2 | `2026-08-14 14:47:04` | 38.5 | 1 | 2 | 0 |
| 113 | 7 | Under-Counter Refrigerator 1 | `2026-08-14 14:45:17` | 35.5 | 1 | 2 | 0 |
| 114 | 9 | Pastry Display Case | `2026-08-14 14:39:20` | 39.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- `reading_id` ordering (107–114) is not strictly chronological by `reading_ts` (e.g., `reading_id` 109 at `14:10:36` precedes `reading_id` 107 at `14:28:36`); always order by `reading_ts`.
- `passed_sanitation_checks` (`2`) and `failed_sanitation_checks` (`0`) are equipment-level aggregates joined onto each reading row; do not sum them across multiple readings for the same `equipment_id`.
- Only 4 of the 15 rows in `equipment` (`equipment_id` 7, 8, 9, 10) appear in `temperature_readings`.
- Historical regulatory context includes 1 row in `health_inspections` (`2026-08-10`) and 3 rows in `inspection_findings` (`2026-08-11`), tracked separately from daily `sanitation_checks`.