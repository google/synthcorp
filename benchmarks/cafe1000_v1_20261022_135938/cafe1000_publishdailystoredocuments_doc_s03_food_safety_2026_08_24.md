# Store s03 Food Safety Log Summary

Operational audit window: 2026-08-01 to 2026-08-24 15:30:00. Store s03 records reflect ongoing refrigeration monitoring, hot holding compliance, and logged sanitation routines.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Temperature capture for walk-in and reach-in cold units; threshold ≤ 41.0°F. |
| Hot Holding Log | Temperature capture for warming units; threshold ≥ 135.0°F. |
| Sanitation Check | Scheduled store-level hygiene inspection logged in `sanitation_checks`. |
| Out of Range | Temperature reading failing established critical control limits. |

## Metric Formulas and Thresholds

- **Out of Range Count** = `COUNT(reading_id)` WHERE `store_id = 3` AND (`temperature_f` < `min_temp_f` OR `temperature_f` > `max_temp_f`). Ground truth for Store s03 is exactly 1 out-of-range reading.
- **Sanitation Completion Rate** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` ÷ `COUNT(check_id)` scheduled across the operational window.
- **Refrigeration Bound** = `temperature_f` ≤ 41.0°F read from `temperature_readings` for chilled storage equipment.
- **Hot Holding Bound** = `temperature_f` ≥ 135.0°F read from `temperature_readings` for heated holding equipment.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Scheduled check window elapsed without logging. | No |
| `IN_RANGE` | Equipment reading within safe temperature limits. | Yes |
| `OUT_OF_RANGE` | Excursion beyond safe limits (Store s03 count = 1). | No |

## Reporting Caveats

- `temperature_excursions` has 0 rows; the 1 excursion for Store s03 must be queried directly from `temperature_readings` where `store_id = 3`.
- `corrective_actions` contains 0 rows; remediation actions for the out-of-range incident are not logged in the relational schema.
- Chain-wide `sanitation_checks` contains 384 rows from 2026-08-01 to 2026-08-24; queries must explicitly filter by `store_id = 3`.
- `ops_mart_food_safety_daily` spans 2026-08-12 to 2026-08-23; daily view partitions (`view_food_safety_log_summary_YYYY_MM_DD`) must be referenced for dates outside that table window.