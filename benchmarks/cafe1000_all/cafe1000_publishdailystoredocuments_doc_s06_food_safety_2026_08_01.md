# Food Safety Log Summary — Store s06 Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Storage unit monitoring record targeting refrigeration below 41.0°F. |
| Hot Holding | Storage unit monitoring record targeting warm holding above 135.0°F. |
| Sanitation Check | Station hygiene audit logged per store shift in `sanitation_checks`. |
| Out-of-Range | A reading in `temperature_readings` violating cold or hot holding limits. |

## 2. Metrics and Formulas

- **Refrigeration Violation Threshold** = `temperature_readings.temperature_f` > 41.0 for equipment assigned to cold holding.
- **Hot Holding Violation Threshold** = `temperature_readings.temperature_f` < 135.0 for equipment assigned to hot holding.
- **Out-of-Range Count** = COUNT(`reading_id`) WHERE reading exceeds bounds. Network total is 2 across 64 readings; store 1 has 1, store 4 has 1, and Store s06 has 0.
- **Sanitation Completion Rate** = Completed rows in `sanitation_checks` ÷ expected shifts. Network completed count is 16 on 2026-08-01.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `IN_RANGE` | Monitored equipment within safe operating temperatures. | Yes |
| `OUT_OF_RANGE` | Excursion event detected (1 in store 1, 1 in store 4). | No |
| `PASSED` | Sanitation check performed and verified without infractions. | Yes |
| `FAILED` | Sanitation check unresolved or marked deficient. | No |

## 4. Reporting Caveats

- Store s06 recorded zero out-of-range readings on 2026-08-01; `view_food_safety_log_summary_2026_08_01` returns only 2 rows (`store_id` 1 with count 1, and `store_id` 4 with count 1).
- `temperature_excursions` and `corrective_actions` contain 0 rows in the database despite the 2 logged out-of-range events.
- All 16 `sanitation_checks` and 64 `temperature_readings` span strictly the 2026-08-01 operational window.
- Log snapshot reflects midday state as of 2026-08-01 15:30:00; closing sanitation and end-of-day cooling cycles are not yet logged.