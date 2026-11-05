# Store s01 Food Safety Log Summary

Operational food safety monitoring for 2026-08-01 through 2026-08-19 covers 1,217 `temperature_readings` and 304 completed `sanitation_checks`.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated units monitored at or below 41°F via `temperature_readings.temp_f`. |
| Hot Holding | Heated units monitored at or above 135°F via `temperature_readings.temp_f`. |
| Temperature Excursion | Reading breach where `temp_f` violates standard holding thresholds. |
| Sanitation Check | Scheduled facility sanitation routine stored in `sanitation_checks`. |

## Bespoke Metrics

- **Cold Holding Compliance**: COUNT(`reading_id`) WHERE `temp_f <= 41.0` ÷ COUNT(`reading_id`) for refrigeration units.
- **Hot Holding Compliance**: COUNT(`reading_id`) WHERE `temp_f >= 135.0` ÷ COUNT(`reading_id`) for hot holding equipment.
- **Out of Range Incidents**: COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` (store_id 1: 2; store_id 6: 1).
- **Sanitation Check Completion**: COUNT(`check_id`) WHERE `status = 'COMPLETED'` (totals 304 records across the chain).

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `IN_RANGE` | Equipment reading within safe thermal bounds. | Yes |
| `OUT_OF_RANGE` | Thermal excursion; Store 1 logged 2 instances, Store 6 logged 1. | No |
| `COMPLETED` | Sanitation verification executed and signed off (304 rows). | Yes |
| `MISSED` | Unperformed sanitation check during scheduled shift window. | No |

## Reporting Caveats

- Out-of-range logs are isolated to store_id 1 (2 readings) and store_id 6 (1 reading) across all 1,217 manual temperature checks.
- A single external health inspection occurred on 2026-08-10 10:00:00, logging 3 records in `inspection_findings` on 2026-08-11.
- `ops_mart_food_safety_daily` aggregates 85 rows between 2026-08-12 and 2026-08-18; it excludes partial-day logs from 2026-08-19.
- Automated sensor records in `iot_readings` (9,120 rows, 38 `iot_alerts`) run independently and do not backfill manual `temperature_readings`.