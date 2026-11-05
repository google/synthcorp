# Store s03 Food Safety Log Summary

Food safety monitoring across refrigeration, hot holding, and sanitation spanning 2026-08-01 to 2026-08-03 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitored via `temperature_readings` (target 33.0°F–40.0°F). |
| Hot Holding | Heated storage monitored via `temperature_readings` (target ≥ 140.0°F). |
| Out of Range | Temperature excursion breaching safe holding thresholds (`is_out_of_range = 1`). |
| Sanitation Check | Surface, equipment, and station sanitization verification row in `sanitation_checks`. |

## Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 8` AND reading breaches safe band. Store s03 (`store_id = 8`) records exactly 1 out-of-range temperature reading.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`. Network volume is 48 completed checks across 2026-08-01 through 2026-08-03.
- **Refrigeration Breach Threshold** = `temperature_readings.temperature` > 40.0°F or < 32.0°F for active cold units.
- **Hot Holding Breach Threshold** = `temperature_readings.temperature` < 140.0°F for active warm units.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection successfully performed and signed off. 48 rows. | Yes |
| `IN_RANGE` | Holding unit operating within mandatory food safety boundaries. | Yes |
| `OUT_OF_RANGE` | Holding unit temperature excursion requiring corrective action. 1 row for `store_id = 8`. | No |

## Reporting Caveats

- Store s03 is cataloged under `store_id = 8` in the monitoring summary, reporting 1 temperature reading out of range.
- The 192 `temperature_readings` and 48 `sanitation_checks` span 2026-08-01 to 2026-08-03; operational table `temperature_excursions` has 0 rows, so rely on `temperature_readings` directly.
- Summary rollups are partitioned by view: `view_food_safety_log_summary_2026_08_01` (2 rows), `view_food_safety_log_summary_2026_08_02` (1 row), and `view_food_safety_log_summary_2026_08_03` (1 row).
- Network-wide telemetry generated 6 `iot_alerts`; do not join `iot_alerts` directly to determine log compliance.