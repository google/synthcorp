# Food Safety Log Summary — 2026-08-12 15:30:00

System totals as of 2026-08-12 15:30:00: 15 `equipment` units, 98 `temperature_readings`, and 24 `sanitation_checks` (2026-08-01 to 2026-08-12). On 2026-08-12, 10 readings (`reading_id` 89–98) were logged across 4 cold-storage units.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Monitored Cold Unit | Equipment logging to `temperature_readings`: `equipment_id` 7 (`Under-Counter Refrigerator 1`), 8 (`Under-Counter Refrigerator 2`), 9 (`Pastry Display Case`), 10 (`Walk-in Refrigerator`). |
| Temperature Excursion | A `temperature_readings` row with `within_range = 0` (`temperature_f` > 41.0°F). |
| Daily Sanitation Tally | Cumulative `passed_sanitation_checks` and `failed_sanitation_checks` attached to each equipment reading row. |

## 2. Metrics & Thresholds

- **Safe Cold-Holding Threshold**: `temperature_f` ≤ 41.0°F; on 2026-08-12, compliant readings ranged from 36.0°F (`reading_id` 97) to 39.0°F (`reading_id` 94, 96, 98).
- **Daily Temperature Compliance Rate** = `SUM(CASE WHEN within_range = 1 THEN 1 ELSE 0 END) / COUNT(reading_id)`. Ran at 0.80 (8/10) on 2026-08-12.
- **Excursion Count** = `COUNT(reading_id)` WHERE `within_range = 0` (2 rows on 2026-08-12, both on `equipment_id` 7).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | Compliant reading (36.0°F–39.0°F on 2026-08-12; 8 rows). | Yes |
| `within_range = 0` | Out-of-range excursion (44.5°F–48.0°F on 2026-08-12; 2 rows). | No |

## 4. 2026-08-12 Temperature Readings & Excursions

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` |
| --- | --- | --- | --- | --- | --- |
| 89 | 7 | Under-Counter Refrigerator 1 | 2026-08-12 08:00:00 | 44.5 | 0 (Excursion) |
| 90 | 7 | Under-Counter Refrigerator 1 | 2026-08-12 09:00:00 | 48.0 | 0 (Excursion) |
| 96 | 7 | Under-Counter Refrigerator 1 | 2026-08-12 14:03:01 | 39.0 | 1 |
| 93 | 10 | Walk-in Refrigerator | 2026-08-12 14:03:07 | 36.5 | 1 |
| 91 | 8 | Under-Counter Refrigerator 2 | 2026-08-12 14:13:06 | 37.0 | 1 |
| 98 | 7 | Under-Counter Refrigerator 1 | 2026-08-12 14:39:31 | 39.0 | 1 |
| 95 | 8 | Under-Counter Refrigerator 2 | 2026-08-12 14:50:47 | 36.5 | 1 |
| 92 | 9 | Pastry Display Case | 2026-08-12 14:51:34 | 37.0 | 1 |
| 94 | 9 | Pastry Display Case | 2026-08-12 14:58:41 | 39.0 | 1 |
| 97 | 10 | Walk-in Refrigerator | 2026-08-12 14:59:42 | 36.0 | 1 |

## 5. Reporting Caveats

- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) repeat per equipment across all 10 rows; use `MAX(passed_sanitation_checks)` grouped by `equipment_id` rather than `SUM()`, which inflates the 4-unit daily total from 8 to 20.
- `equipment_id` 7 logged 4 readings on 2026-08-12 (2 morning excursions at 08:00:00 and 09:00:00, 2 afternoon recovery checks), whereas `equipment_id` 8, 9, and 10 logged 2 afternoon readings each.