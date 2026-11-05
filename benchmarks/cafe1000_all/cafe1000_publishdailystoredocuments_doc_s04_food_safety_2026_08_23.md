# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Chilled food storage unit monitoring recorded in `temperature_readings`. |
| Hot Holding | Heated storage monitoring maintaining prepared items above safe limits in `temperature_readings`. |
| Sanitation Check | Scheduled store hygiene verification tracked in `sanitation_checks`. |
| Inspection Finding | Documented violation item from official reviews in `inspection_findings`. |

## Monitoring Metrics & Thresholds

- **Cold Holding Excursion** = `temperature_readings.temp_value` > 41.0°F for refrigeration units.
- **Hot Holding Excursion** = `temperature_readings.temp_value` < 135.0°F for hot holding units.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), evaluated daily per store.
- **Out-of-Range Incidence** = COUNT(`reading_id`) WHERE `temp_value` outside equipment operating bands, evaluated against `temperature_readings`.

## Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and logged. | Yes |
| `MISSED` | Required interval lapsed without audit entry. | No |
| `PASS` | Temperature reading within defined safety envelope. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached holding threshold. | No |

## Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range events must be queried directly from `temperature_readings` (1,473 total network rows).
- Total network `sanitation_checks` contains 368 records spanning 2026-08-01 through 2026-08-23.
- Downstream mart `ops_mart_food_safety_daily` contains 129 rows across the operational window 2026-08-12 to 2026-08-22.
- `view_food_safety_log_summary_2026_08_23` reflects 0 rows due to the 2026-08-23 15:30:00 simulation cutoff before end-of-day batch processing.