# Food Safety Log Summary — 2026-08-08 15:30:00

Store-wide food safety telemetry covers 15 `equipment` units, 64 `temperature_readings`, and 16 `sanitation_checks` (`2026-08-01` to `2026-08-08`). This afternoon batch (`reading_id` 57 to 64) logs 8 readings across 4 refrigeration units.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Log | One row in `temperature_readings` linked to an `equipment_id` and timestamped via `reading_ts`. |
| Out-of-Range Event | Any `temperature_readings` row where `within_range = 0`. |
| Sanitation Audit | Paired inspection counts (`passed_sanitation_checks`, `failed_sanitation_checks`) from the 16 `sanitation_checks` rows. |

## 2. Metrics & Thresholds

- **Batch Compliance Rate** = `SUM(within_range) / COUNT(reading_id)`. Target is 1.00; the 2026-08-08 15:30:00 batch ran at 1.00 (8 of 8).
- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `within_range = 0`. Exactly 0 out-of-range readings occurred in the 57–64 batch.
- **Sanitation Failure Rate** = `SUM(failed_sanitation_checks) / (SUM(passed_sanitation_checks) + SUM(failed_sanitation_checks))`. Batch ran at 0.00 (0 failed, 2 passed per equipment unit).
- **Safe Holding Band** = `temperature_f` ≤ 40.0°F for cold holding; batch values ranged from 36.5°F (`reading_id` 58, 64) to 40.0°F (`reading_id` 59).

## 3. Status Encodings & Batch Log

| Stored value (`within_range`) | Meaning | Counts as Compliant |
| --- | --- | --- |
| `1` | Temperature inside safe band (8 rows in batch 57–64). | Yes |
| `0` | Temperature excursion out of range (0 rows in batch 57–64). | No |

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 57 | 7 | Under-Counter Refrigerator 1 | 2026-08-08 14:44:41 | 37.5 | 1 | 2 | 0 |
| 58 | 9 | Pastry Display Case | 2026-08-08 14:08:29 | 36.5 | 1 | 2 | 0 |
| 59 | 8 | Under-Counter Refrigerator 2 | 2026-08-08 14:41:49 | 40.0 | 1 | 2 | 0 |
| 60 | 9 | Pastry Display Case | 2026-08-08 14:47:03 | 37.0 | 1 | 2 | 0 |
| 61 | 10 | Walk-in Refrigerator | 2026-08-08 14:56:08 | 38.0 | 1 | 2 | 0 |
| 62 | 8 | Under-Counter Refrigerator 2 | 2026-08-08 14:11:17 | 38.5 | 1 | 2 | 0 |
| 63 | 10 | Walk-in Refrigerator | 2026-08-08 14:55:25 | 38.0 | 1 | 2 | 0 |
| 64 | 7 | Under-Counter Refrigerator 1 | 2026-08-08 14:17:05 | 36.5 | 1 | 2 | 0 |

## 4. Reporting Caveats

- **Zero Out-of-Range Citations**: No `temperature_readings` in `reading_id` 57–64 had `within_range = 0`; `reading_id` 59 hit the 40.0°F upper bound on `Under-Counter Refrigerator 2` (`equipment_id` 8) at `2026-08-08 14:41:49` and remained `within_range = 1`.
- **Sanitation Aggregation**: `passed_sanitation_checks = 2` and `failed_sanitation_checks = 0` areequipment-level daily totals joined to each reading; do not sum them across multiple readings of the same `equipment_id`.
- **Non-Monotonic Timestamps**: `reading_id` is not strictly ordered by `reading_ts` (e.g., `reading_id` 64 at `14:17:05` precedes `reading_id` 57 at `14:44:41`); always order time-series queries by `reading_ts`.