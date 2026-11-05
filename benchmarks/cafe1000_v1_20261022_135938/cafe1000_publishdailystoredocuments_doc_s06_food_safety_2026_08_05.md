# Store s06 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated equipment temperature logged in `temperature_readings` (`target_min` to `target_max`). |
| Hot Holding | Heated holding equipment monitored in `temperature_readings` to maintain food above minimum holding thresholds. |
| Sanitation Check | Daily verified cleaning and sanitizing checklist logged in `sanitation_checks`. |
| Out-of-Range Reading | A log where `temperature_readings.temp_value` falls outside unit operational bounds. |

## Bespoke Metric Formulas and Thresholds

- **Out-of-Range Temperature Count** = `COUNT(reading_id)` WHERE `temp_value < target_min OR temp_value > target_max`. Chain-wide total is 3 across 320 records (`store_id` 1: 1, `store_id` 2: 1, `store_id` 8: 1; Store s06: 0).
- **Sanitation Completion Total** = `COUNT(check_id)` in `sanitation_checks` between 2026-08-01 and 2026-08-05; 80 total checks logged chain-wide across 20 stores.
- **Excursion Incident Rate** = `COUNT(excursion_id)` in `temperature_excursions` ÷ `COUNT(reading_id)`; currently 0.0% (0 formal excursions logged across 320 readings).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within target range (317 of 320 `temperature_readings`). | Yes |
| `OUT_OF_RANGE` | Equipment reading breached bounds (3 total: store 1, store 2, store 8). | No |
| `COMPLETED` | Verified sanitation check executed (80 rows in `sanitation_checks`). | Yes |

## Reporting Caveats

- Store s06 (`store_id = 6`) maintained zero out-of-range readings; all 3 network temperature anomalies were isolated to `store_id` 1, `store_id` 2, and `store_id` 8 (1 each).
- The `temperature_excursions` and `corrective_actions` tables contain 0 rows despite 3 out-of-range readings in `temperature_readings`.
- All 80 records in `sanitation_checks` are dated from 2026-08-01 through 2026-08-05, averaging 4 completed checks per store location.
- Formal health inspection audits (`health_inspections`, `inspection_findings`) contain 0 rows through the simulation timestamp 2026-08-05 15:30:00.