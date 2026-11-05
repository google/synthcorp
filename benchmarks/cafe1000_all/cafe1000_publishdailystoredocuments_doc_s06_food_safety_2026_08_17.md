# Food Safety Log Summary: Store s06 Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` covering refrigeration and hot holding equipment (1,088 total rows). |
| Out-of-Range | A temperature reading outside safe limits. Recorded in `store_id = 3` (1 count) and `store_id = 4` (1 count). |
| Sanitation Check | Task record in `sanitation_checks` verifying completed cleaning routines (272 total rows). |
| Inspection Finding | Health audit violation logged in `inspection_findings` (3 total rows). |

## Metric Formulas & Thresholds

- **Out-of-Range Count** = COUNT(`temperature_readings.reading_id`) WHERE reading is beyond limits; yields 1 for `store_id = 3` and 1 for `store_id = 4`.
- **Refrigeration Bound** = `temperature_readings.temp_value` ≤ 41.0°F for cold storage units.
- **Hot Holding Bound** = `temperature_readings.temp_value` ≥ 135.0°F for heated storage units.
- **Completed Sanitation Rate** = COUNT(`sanitation_checks.check_id`) WHERE status indicates completion ÷ total scheduled checks; evaluates across 272 rows spanning 2026-08-01 through 2026-08-17.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure fully executed and signed off. | Yes |
| `MISSED` | Scheduled refrigeration, holding, or sanitation log omitted. | No |
| `IN_RANGE` | Equipment temperature within food safety limits. | Yes |
| `OUT_OF_RANGE` | Temperature breached safe holding limits (store 3: 1, store 4: 1). | No |

## Reporting Caveats

- Store s06 has 0 out-of-range temperature readings; out-of-range logs are isolated strictly to `store_id = 3` (1) and `store_id = 4` (1).
- `temperature_excursions` and `corrective_actions` contain 0 rows; queries must derive violations directly from `temperature_readings`.
- `health_inspections` has 1 record on 2026-08-10 10:00:00 with 3 associated records in `inspection_findings` on 2026-08-11.
- `view_food_safety_log_summary_*` snapshots contain 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.