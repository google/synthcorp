# Store s02 Food Safety Log Reference

Operational reference for Store s02 temperature monitoring and sanitation audits through 2026-08-20 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitored via `temperature_readings` for chillers and walk-in coolers. |
| Hot Holding | Temperature maintenance for prepared hot food units logged in `temperature_readings`. |
| Sanitation Check | Routine shift sanitation and chemical concentration audit logged in `sanitation_checks`. |
| Temperature Excursion | A raw reading outside safe hold thresholds; raw events exist in `temperature_readings`. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Hold Compliance** = `temperature_f <= 41.0` reading from `temperature_readings.temperature_f` where unit type is refrigeration.
- **Hot Hold Compliance** = `temperature_f >= 135.0` reading from `temperature_readings.temperature_f` where unit type is hot holding.
- **Out of Range Count** = COUNT(`reading_id`) from `temperature_readings` where `temperature_f > 41.0` (cold hold) or `temperature_f < 135.0` (hot hold).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ scheduled checks, tracked against 320 system-wide rows in `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified. | Yes |
| `MISSED` | Shift ended without logged sanitation audit. | No |
| `IN_SPEC` | Reading falls within safe holding band. | Yes |
| `EXCURSION` | Reading outside mandatory food safety thresholds. | No |

## 4. Reporting Caveats

- Dedicated excursion table `temperature_excursions` contains 0 rows; all out-of-range events must be queried directly from `temperature_readings` (1,281 system rows).
- Table `corrective_actions` contains 0 rows; corrective action logs for out-of-range temperatures must not be joined.
- Sanitation tracking in `sanitation_checks` spans 2026-08-01 through 2026-08-20 across 320 records; daily rollup `ops_mart_food_safety_daily` (98 rows) only covers 2026-08-12 to 2026-08-19.
- Daily food safety views report zero logged entries on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20 (`view_food_safety_log_summary_...` = 0 rows).