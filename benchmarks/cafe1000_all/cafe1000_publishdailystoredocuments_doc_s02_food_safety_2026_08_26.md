# Store s02 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A `temperature_readings` record falling outside holding boundary limits. |
| Sanitation Check | A logged sanitation and hygiene inspection record in `sanitation_checks`. |
| Food Safety Daily Mart | Aggregated compliance record stored in `ops_mart_food_safety_daily`. |
| Inspection Finding | Documented non-compliance entry recorded in `inspection_findings`. |

## 2. Metric Formulas & Thresholds

- **Refrigeration Excursion**: Flagged when `temperature_readings.temp_f` > 41.0°F for active cold storage equipment.
- **Hot Holding Excursion**: Flagged when `temperature_readings.temp_f` < 135.0°F for active hot holding units.
- **Completed Sanitation Check Count**: COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'`.
- **Daily Food Safety Compliance Rate**: SUM(`compliant_checks`) / SUM(`total_checks`) from `ops_mart_food_safety_daily`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified. | Yes |
| `PENDING` | Sanitation check scheduled but not yet performed. | No |
| `OUT_OF_RANGE` | Equipment reading breached safe holding parameters. | Yes (as excursion) |
| `NORMAL` | Equipment temperature within certified tolerances. | No (pass) |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; all excursion events must be evaluated directly against `temperature_readings` (1,665 total rows) or `iot_alerts` (52 total rows).
- Daily log summary views (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26.
- `ops_mart_food_safety_daily` contains 166 records spanning strictly 2026-08-12 to 2026-08-25; reporting before 2026-08-12 requires querying base table `sanitation_checks` (416 rows).
- The network logged exactly 1 health inspection on 2026-08-10 10:00:00 in `health_inspections`, generating 3 inspection findings on 2026-08-11.