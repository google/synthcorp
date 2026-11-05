# Store s05 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | Temperature reading outside refrigeration or hot-holding limits; Store ID 3 has 1 logged event. |
| Sanitation Check | Operational cleaning and hygiene check logged in `sanitation_checks` (384 rows, 2026-08-01 to 2026-08-24). |
| Food Safety Daily Log | Daily store compliance record stored in `ops_mart_food_safety_daily` (140 rows, 2026-08-12 to 2026-08-23). |

## 2. Bespoke Metric Formulas and Thresholds

- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `is_out_of_range = TRUE`; evaluates to 1 for Store ID 3 (`store_id = 3`, network total `temperature_readings` = 1,537).
- **Sanitation Completion Total** = `COUNT(check_id)` from `sanitation_checks`; network total is 384 completed tasks across all stores.
- **Health Inspection Findings** = `COUNT(finding_id)` from `inspection_findings`; evaluates to 3 findings associated with the single inspection event on 2026-08-10 in `health_inspections`.

## 3. Status Code and Category Encodings

| Stored Value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `TRUE` | Reading is out of range; recorded for `store_id = 3` (`out_of_range_count = 1`). | No |
| `FALSE` | Reading is within acceptable hot holding or refrigeration temperature limits. | Yes |
| `COMPLETED` | Sanitation check executed and logged in `sanitation_checks`. | Yes |

## 4. Reporting Caveats

- Dedicated tracking tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events must be queried directly from `temperature_readings`.
- Store s05 maps to `store_id = 3` in log summaries, which produced exactly 1 out-of-range temperature reading.
- Aggregated rollups in `ops_mart_food_safety_daily` cover 2026-08-12 through 2026-08-23, whereas raw logs in `sanitation_checks` begin on 2026-08-01.
- Snapshot views (`view_food_safety_log_summary_*`) return 0 rows on certain operational dates (e.g., 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23).