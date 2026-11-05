# Food Safety Log Summary — 2026-08-13 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One `temperature_readings` row (106 total database rows); logs `temperature_f` and `within_range` at `reading_ts` for an `equipment_id`. |
| Sanitation Check | One `sanitation_checks` row (26 total rows, 2026-08-01 to 2026-08-13); joined to `equipment` to compute `passed_sanitation_checks` and `failed_sanitation_checks`. |
| Monitored Refrigeration | 4 active cold-storage units (`equipment_id` 7, 8, 9, 10) out of 15 total `equipment` rows (commissioned 2026-05-03). |

## 2. Metrics & Thresholds

- **Safe Cold Holding Threshold** = `temperature_f` <= 40.0°F; readings meeting this threshold store `within_range = 1` (observed window range: 35.5°F to 40.0°F).
- **Out-of-Range Exceptions** = COUNT(`reading_id`) WHERE `within_range = 0`. For the 2026-08-13 afternoon window (`reading_id` 99–106), out-of-range count = 0.
- **Window Compliance Rate** = SUM(`within_range`) ÷ COUNT(`reading_id`) = 8 ÷ 8 (100.0%).
- **Unit Sanitation Tally** = `passed_sanitation_checks` = 2 and `failed_sanitation_checks` = 0 per evaluated unit.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | Temperature within food safety limits (`reading_id` 99–106, 8 rows in window). | Yes |
| `within_range = 0` | Out-of-range temperature exception (0 rows in window; none cited). | No |
| `failed_sanitation_checks = 0` | Zero failed sanitation checks on the equipment unit. | Yes |

## 4. Logged Readings (2026-08-13 14:01:55 to 14:49:08)

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 99 | 7 | Under-Counter Refrigerator 1 | 2026-08-13 14:35:33 | 39.5 | 1 | 2 | 0 |
| 100 | 10 | Walk-in Refrigerator | 2026-08-13 14:01:55 | 40.0 | 1 | 2 | 0 |
| 101 | 10 | Walk-in Refrigerator | 2026-08-13 14:44:42 | 36.0 | 1 | 2 | 0 |
| 102 | 8 | Under-Counter Refrigerator 2 | 2026-08-13 14:49:08 | 35.5 | 1 | 2 | 0 |
| 103 | 8 | Under-Counter Refrigerator 2 | 2026-08-13 14:38:38 | 39.0 | 1 | 2 | 0 |
| 104 | 7 | Under-Counter Refrigerator 1 | 2026-08-13 14:14:28 | 35.5 | 1 | 2 | 0 |
| 105 | 9 | Pastry Display Case | 2026-08-13 14:48:26 | 37.5 | 1 | 2 | 0 |
| 106 | 9 | Pastry Display Case | 2026-08-13 14:31:44 | 38.0 | 1 | 2 | 0 |

## 5. Reporting Caveats

- `reading_id` sequence (99–106) is not strictly chronological by `reading_ts`; order by `reading_ts` rather than `reading_id` when calculating time-series deltas.
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) are equipment-level aggregates repeated on each reading row; summing them across `reading_id` 99–106 double-counts checks by 2x per unit.
- No `within_range = 0` rows occurred in this batch; historical compliance queries must scan all 106 rows in `temperature_readings`, 1 row in `health_inspections` (2026-08-10), and 3 rows in `inspection_findings` (2026-08-11).