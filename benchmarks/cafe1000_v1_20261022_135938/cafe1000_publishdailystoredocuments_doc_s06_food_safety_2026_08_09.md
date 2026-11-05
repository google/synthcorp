# Store s06 Food Safety Log Reference: Refrigeration & Sanitation Monitoring

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A `temperature_readings` record falling outside prescribed operational thresholds. |
| Completed Sanitation Check | A verification logged in `sanitation_checks` indicating completed shift cleaning. |
| Cold Holding | Continuous refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Heating unit temperature tracking recorded in `temperature_readings`. |

## 2. Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`.
- **Sanitation Completion Total** = COUNT(`check_id`) from `sanitation_checks`; exactly 144 completed logs across 2026-08-01 through 2026-08-09.
- **Reading Volume per Store** = COUNT(`reading_id`) across 576 total records logged in `temperature_readings`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading falls within safe operational limits. | Yes |
| `OUT_OF_RANGE` | Equipment reading violates hot or cold holding thresholds. | No |
| `COMPLETED` | Sanitation procedure executed and signed off. | Yes |
| `PENDING` | Sanitation check scheduled but not yet marked complete. | No |

## 4. Temperature Monitoring by Store

| Store ID | Stored Code | Out-of-Range Count | Status |
| --- | --- | --- | --- |
| `4` | `s04` | 1 | Attention required |
| `5` | `s05` | 2 | Action required |
| `6` | `s06` | 0 | Fully compliant |

## 5. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` contains 0 rows; daily pipeline aggregations on 2026-08-07 return null results.
- `sanitation_checks` contains exactly 144 rows spanning 2026-08-01 to 2026-08-09; queries must not expect missing check fills prior to 2026-08-01.
- Total network out-of-range events across 576 records are isolated to `store_id = 4` (1 reading) and `store_id = 5` (2 readings); Store `s06` has 0 out-of-range events.
- Daily summary row counts in `view_food_safety_log_summary_*` vary between 1 and 3 rows on reporting days (3 rows on 2026-08-04, 2026-08-05, and 2026-08-06).