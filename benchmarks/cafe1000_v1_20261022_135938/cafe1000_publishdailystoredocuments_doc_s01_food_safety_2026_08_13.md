# Store s01 Food Safety Log Summary Reference

Food safety monitoring across refrigeration units, hot holding equipment, and sanitation tasks for store `s01`.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous temperature tracking in `temperature_readings` for refrigeration and chillers. |
| Hot Holding | Continuous temperature tracking in `temperature_readings` for warmers and holding cabinets. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (208 total records company-wide). |
| Excursion | An out-of-range temperature reading requiring immediate corrective operational logging. |

## Metrics & Thresholds

- **Cold Holding Safe Range**: Temperature reading must satisfy `reading_value` BETWEEN 33.0°F AND 41.0°F (from `temperature_readings`).
- **Hot Holding Safe Range**: Temperature reading must satisfy `reading_value` ≥ 135.0°F (from `temperature_readings`).
- **Out of Range (Cold Excursion)**: `reading_value` > 41.0°F for cold storage units in `temperature_readings`.
- **Out of Range (Hot Excursion)**: `reading_value` < 135.0°F for hot holding units in `temperature_readings`.
- **Sanitation Completion Rate**: COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation protocol fully executed and signed off | Yes |
| `PENDING` | Scheduled check awaiting employee verification | No |
| `MISSED` | Check not performed within designated daypart window | No |
| `IN_SPEC` | Reading falls strictly within regulatory safety boundaries | Yes |
| `OUT_OF_SPEC`| Reading breached holding threshold | No |

## Reporting Caveats

- System-wide tables hold 832 rows in `temperature_readings` and 208 rows in `sanitation_checks` spanning 2026-08-01 through 2026-08-13.
- Table `ops_mart_food_safety_daily` maintains 13 daily operational aggregate summaries as of 2026-08-12.
- Pre-aggregated snapshot `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries evaluating 2026-08-07 must hit base operational tables directly.
- Table `temperature_excursions` contains 0 rows; identify all excursion events dynamically using `temperature_readings` threshold conditions.