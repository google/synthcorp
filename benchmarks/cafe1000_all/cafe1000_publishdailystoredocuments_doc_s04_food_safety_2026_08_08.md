# Store s04 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Reading | Cool holding monitoring entry recorded in `temperature_readings`. |
| Hot Holding Reading | Heated storage check logged in `temperature_readings`. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks`. |
| Out of Range | Stored temperature value falling outside prescribed cold or hot boundaries. |

## 2. Bespoke Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(*) FROM `temperature_readings` exceeding holding limits; network total is 2 out of 512 readings (`store_id = 1`: 1, `store_id = 8`: 1, Store 4: 0).
- **Completed Sanitation Checks** = COUNT(*) FROM `sanitation_checks`; exactly 128 checks logged across all units between 2026-08-01 and 2026-08-08.
- **Excursion Incident Threshold** = COUNT(*) FROM `temperature_excursions`; 0 records exist across all 20 stores.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLIANT` | Reading within safe refrigeration or hot holding limit. | Yes |
| `OUT_OF_RANGE` | Reading breached holding boundaries (Store 1: 1, Store 8: 1). | No |
| `COMPLETED` | Sanitation procedure fully verified (128 rows). | Yes |

## 4. Reporting Caveats

- Store 4 (`s04`) maintained zero out-of-range readings; all 2 out-of-range occurrences belong strictly to `store_id` 1 and `store_id` 8.
- Both `temperature_excursions` and `corrective_actions` contain 0 rows, meaning observed out-of-range readings generated no formal incident escalations.
- Sanitation checks and temperature monitoring are tracked across 120 equipment assets in 20 stores.
- Daily food safety log summary views (`view_food_safety_log_summary_*`) range from 0 to 3 rows per day; query individual daily views rather than expecting unified mart tables (`ops_mart_food_safety_daily` has 0 rows).