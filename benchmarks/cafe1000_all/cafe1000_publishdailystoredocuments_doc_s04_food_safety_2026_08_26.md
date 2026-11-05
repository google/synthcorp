# Store s04 Food Safety Log Summary

Operational reference for store `s04` monitoring logs across refrigeration, hot holding, and sanitation workflows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous temperature monitoring for refrigeration units via `temperature_readings`. |
| Hot Holding | Continuous temperature monitoring for warming units via `temperature_readings`. |
| Sanitation Check | Routine hygiene verification task logged in `sanitation_checks`. |
| Temperature Excursion | Logged incident when an equipment reading breaches safe operational bounds. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Safe Bound** = Reading in `temperature_readings.temperature` must not exceed 40.0°F (4.4°C). Breaches log to `temperature_excursions`.
- **Hot Holding Safe Bound** = Reading in `temperature_readings.temperature` must remain at or above 140.0°F (60.0°C).
- **Sanitation Task Completion** = Verified rows in `sanitation_checks` where `status = 'COMPLETED'` across operational dates 2026-08-01 through 2026-08-26 (416 total network records).
- **Logged Excursion Total** = COUNT rows in `temperature_excursions`. Total currently sits at 0 rows.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged | Yes |
| `PENDING` | Scheduled check awaiting employee sign-off | No |
| `PASS` | Temperature reading within acceptable parameters | Yes |
| `FAIL` | Reading outside parameters; requires excursion log | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows despite 1,665 records in `temperature_readings`, meaning no out-of-range events were escalated to excursions.
- `corrective_actions` has 0 rows logged across the operational window (2026-08-01 to 2026-08-26).
- Daily log views (`view_food_safety_log_summary_*`) contain 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26.
- A single health inspection occurred on 2026-08-10 10:00:00 producing 3 records in `inspection_findings` dated 2026-08-11.