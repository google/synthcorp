# Store s08 Food Safety Log Summary

Operational monitoring reference for refrigeration, hot holding, and sanitation compliance across corporate store `s08` (Pacific Time).

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A reading outside critical limits; tracked in `temperature_excursions` (0 systemwide rows). |
| Out of Range | Manual or IoT temperature reading falling outside equipment operating thresholds. |
| Sanitation Check | Scheduled hygiene or sanitization audit recorded in `sanitation_checks`. |
| Food Safety Daily | Daily compliance aggregation published to `ops_mart_food_safety_daily`. |

## Metrics and Thresholds

- **Refrigeration Operating Range**: 33.0°F to 40.0°F evaluated on `temperature_readings.temp_value` for cold storage units.
- **Hot Holding Threshold**: Minimum 140.0°F evaluated on `temperature_readings.temp_value` for active holding equipment.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) completed ÷ target checks required per shift template.
- **Critical Excursion Rate** = COUNT(`temperature_excursions.excursion_id`) = 0 records recorded across the simulation window.

## Status and Category Encodings

| Stored Value | Category / Meaning | Counts Compliance |
| --- | --- | --- |
| `PASS` | Reading or sanitation task verified within range | Yes |
| `FAIL` | Reading breach or incomplete task requiring remedy | No |
| `CORRECTED` | Excursion resolved on-shift per SOP | Yes |
| `ESCALATED` | Unresolved unit issue flagged to `maintenance_work_orders` | No |

## Reporting Caveats

- Systemwide `temperature_excursions` holds 0 rows; all 1,473 readings in `temperature_readings` resolved without generating an excursion ticket.
- `sanitation_checks` logged 368 total network completions between 2026-08-01 and 2026-08-23.
- Daily food safety views (`view_food_safety_log_summary_YYYY_MM_DD`) show 0 flag rows for store `s08` on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- `ops_mart_food_safety_daily` aggregates 129 records running exclusively from 2026-08-12 through 2026-08-22; queries prior to 2026-08-12 must inspect raw `temperature_readings`.