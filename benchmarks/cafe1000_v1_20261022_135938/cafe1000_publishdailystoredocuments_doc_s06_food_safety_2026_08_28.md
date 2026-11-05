# Store s06 Food Safety Log Summary

Food safety monitoring reference covering refrigeration, hot holding, temperature excursion logs, and sanitation check logs through 2026-08-28 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled temperature audit targeting cold storage units below 41°F. |
| Hot Holding Log | Temperature audit targeting hot-holding equipment maintained above 135°F. |
| Excursion | A `temperature_readings` record with values breaching operational thresholds. |
| Sanitation Check | Routine sanitation log recorded in `sanitation_checks` (448 total network rows). |

## Bespoke Metrics & Thresholds

- **Out-of-Range Temperature Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`. Store 6 (`store_id = 6`) logged exactly 1 excursion; store 2 (`store_id = 2`) logged 1 excursion across the network.
- **Cold Holding Compliant Limit** = `temperature_readings.temperature` ≤ 41.0°F. Readings above 41.0°F flag an excursion.
- **Hot Holding Compliant Limit** = `temperature_readings.temperature` ≥ 135.0°F. Readings below 135.0°F flag an excursion.
- **Sanitation Task Completion Count** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks`.

## Status Code Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified | Yes |
| `INCOMPLETE` | Sanitation task flagged but unfinished | No |
| `IN_RANGE` | Equipment temperature within food safety limits | Yes |
| `OUT_OF_RANGE` | Temperature excursion requiring corrective action | No |

## Reporting Caveats

- Total recorded out-of-range events across 1,793 `temperature_readings` rows are isolated to `store_id = 2` (1 reading) and `store_id = 6` (1 reading).
- `sanitation_checks` covers 448 entries spanning 2026-08-01 to 2026-08-28; unlogged checks indicate non-execution rather than zero records.
- Mart-level rollups in `ops_mart_food_safety_daily` contain 189 rows limited to the operational window 2026-08-12 through 2026-08-27.
- Standalone excursion alerts in `temperature_excursions` contain 0 rows; queries must inspect raw `temperature_readings` directly.