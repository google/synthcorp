# Store s05 Food Safety Log Summary

Summary of refrigeration, hot holding monitoring, and sanitation checks across operating stores as of 2026-08-22 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` tracking refrigeration or hot holding holding units. |
| Out of Range Excursion | A reading where measured temperature violates food safety holding thresholds. |
| Sanitation Check | Routine operational audit recorded in `sanitation_checks` validating store cleanliness. |
| Health Inspection | Official audit logged in `health_inspections` evaluated alongside `inspection_findings`. |

## Metrics & Thresholds

- **Total Logged Temperature Readings**: Count of rows in `temperature_readings` (1,409 rows total across the chain).
- **Completed Sanitation Checks**: Count of rows in `sanitation_checks` (352 completed checks).
- **Out of Range Count**: Sum of non-compliant temperature events; store 2 recorded 1 out-of-range event (`store_id = 2`, `out_of_range_count = 1`) and store 4 recorded 1 out-of-range event (`store_id = 4`, `out_of_range_count = 1`).
- **Inspection Finding Rate**: Count of rows in `inspection_findings` (3 findings recorded) relative to `health_inspections` (1 inspection on 2026-08-10 10:00:00).

## Incident & Finding Status

| Stored Entity / Metric | Event Count | Evaluated as Food Safety Incident |
| --- | --- | --- |
| `temperature_readings` (Store 2) | 1 out of range | Yes |
| `temperature_readings` (Store 4) | 1 out of range | Yes |
| `sanitation_checks` | 352 completed | No (Standard Compliance) |
| `inspection_findings` | 3 findings | Yes |
| `incident_reports` | 41 logged | Evaluated per case |

## Reporting Caveats

- Out-of-range readings are isolated to store 2 (`out_of_range_count = 1`) and store 4 (`out_of_range_count = 1`); store 5 (`s05`) recorded 0 out-of-range temperature readings.
- `temperature_excursions` table contains 0 rows; excursions are captured directly via `temperature_readings` logs.
- Daily food safety views (`view_food_safety_log_summary_*`) vary between 0 and 4 rows depending on inspection and excursion reporting dates between 2026-08-01 and 2026-08-22.
- The single chain health inspection occurred on 2026-08-10 10:00:00 with findings logged on 2026-08-11.