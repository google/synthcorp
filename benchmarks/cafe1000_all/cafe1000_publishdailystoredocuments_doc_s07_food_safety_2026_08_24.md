# Store s07 Food Safety Log Reference

Summary of refrigeration, hot holding, and sanitation monitoring across operational logs spanning 2026-08-01 to 2026-08-24.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Unit refrigeration check logged in `temperature_readings` targeting perishable dairy and food items. |
| Hot Holding | Logged warming unit temperature record for prepared hot items. |
| Sanitation Check | Routine shift-level surface and equipment cleaning audit recorded in `sanitation_checks`. |
| Out-of-Range Excursion | A logged temperature value violating cold storage or hot holding safety thresholds. |

## Metrics & Thresholds

- **Cold Holding Threshold** = `temperature` ≤ 40.0°F; values > 41.0°F flag `is_out_of_range = TRUE`.
- **Hot Holding Threshold** = `temperature` ≥ 140.0°F; values < 135.0°F flag `is_out_of_range = TRUE`.
- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`; evaluates to 1 for `store_id = 3`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`). Network total across all stores is 384 completed checks.

## Check Status Encodings

| Stored value | Meaning | Compliance status | Counts toward completion |
| --- | --- | --- | --- |
| `COMPLETED` | Sanitation audit finished and verified by shift lead. | PASS | Yes |
| `IN_SPEC` | Reading within valid refrigeration/holding bounds. | PASS | Yes |
| `OUT_OF_RANGE` | Reading exceeds critical thermal limits. | FAIL | No |
| `MISSED` | Required scheduled window elapsed without entry. | FAIL | No |

## Reporting Caveats

- For `store_id = 3` (s07), exactly 1 temperature reading is recorded as out of range across 1,537 network readings.
- The `temperature_excursions` and `corrective_actions` operational tables contain 0 rows; non-compliant events remain captured strictly in `temperature_readings`.
- Specific snapshot dates (`view_food_safety_log_summary_2026_08_07`, `2026_08_13`, `2026_08_15`, `2026_08_20`, and `2026_08_23`) report 0 rows due to batch ingestion windows.
- Network inspection data reflects 1 health inspection record (2026-08-10 10:00:00) with 3 inspection findings logged on 2026-08-11.