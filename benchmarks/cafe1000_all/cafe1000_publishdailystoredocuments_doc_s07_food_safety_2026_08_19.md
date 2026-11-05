# Store s07 Food Safety Log Summary: Refrigeration & Sanitation

Operational food safety monitoring log covering 1,217 temperature readings across stores and 304 sanitation checks logged between 2026-08-01 and 2026-08-19.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading outside safe threshold limits for refrigeration or hot holding equipment. |
| Sanitation Check | Routine sanitation log row stored in `sanitation_checks` verifying station hygiene compliance. |
| Temperature Excursion | Unresolved equipment excursion incident recorded in `temperature_excursions` (currently 0 rows). |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(*) FROM `temperature_readings` WHERE reading falls outside equipment safe temperature limits.
  - Store 1 (`store_id = 1`): 2 out-of-range readings.
  - Store 6 (`store_id = 6`): 1 out-of-range reading.
  - Store 7 (`store_id = 7` / `s07`): 0 out-of-range readings.
- **Sanitation Completion Total** = COUNT(*) FROM `sanitation_checks` WHERE `store_id` matches target (total company-wide completions: 304 rows between 2026-08-01 and 2026-08-19).
- **Critical Excursion Action Threshold** = 1 reading beyond safe holding limits requires logging a maintenance work order (`maintenance_work_orders` total 3 rows).

## 3. Status & Finding Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `IN_RANGE` | Equipment temperature within holding band. | Yes |
| `OUT_OF_RANGE` | Reading breaches holding standards (Store 1: 2, Store 6: 1). | No |
| `COMPLETED` | Sanitation check executed and logged. 304 checks total. | Yes |
| `HEALTH_INSPECTION` | External health inspection (1 row on 2026-08-10 10:00:00). | Evaluated separately |

## 4. Reporting Caveats

- `ops_mart_food_safety_daily` spans 2026-08-12 to 2026-08-18 (85 rows); earlier checks must be read directly from `temperature_readings` (1,217 rows) or `sanitation_checks` (304 rows).
- Only 1 official health inspection is recorded (2026-08-10 10:00:00) yielding 3 inspection findings dated 2026-08-11.
- `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range incidents did not trigger formal escalated excursion workflows.
- Store daily views `view_food_safety_log_summary_YYYY_MM_DD` contain 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.