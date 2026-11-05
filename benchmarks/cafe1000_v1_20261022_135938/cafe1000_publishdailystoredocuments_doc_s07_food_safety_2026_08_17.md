# Store Food Safety Log Summary: Refrigeration, Hot Holding & Sanitation

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding equipment temperature tracking maintained at or below 41°F. |
| Hot Holding Log | Hot holding equipment temperature tracking maintained at or above 135°F. |
| Sanitation Check | Routine sanitation task verified and recorded in `sanitation_checks` (272 rows). |
| Out of Range Reading | Any entry in `temperature_readings` that violates holding safety limits. |

## Bespoke Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) in `temperature_readings` where `temperature` exceeds equipment range; evaluates to 1 for `store_id = 3` and 1 for `store_id = 4` (2 total across 1,088 readings).
- **Sanitation Checks Completed** = COUNT(`check_id`) in `sanitation_checks` spanning 2026-08-01 to 2026-08-17; totals 272 checks network-wide.
- **Cold Holding Safety Limit** = `temperature_readings.temperature` ≤ 41°F.
- **Hot Holding Safety Limit** = `temperature_readings.temperature` ≥ 135°F.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Verified sanitation check in `sanitation_checks` (272 records). | Yes |
| `PASS` | Temperature reading within legal threshold (1,086 records in `temperature_readings`). | Yes |
| `OUT_OF_RANGE` | Temperature deviation breach: `store_id = 3` (1 record) and `store_id = 4` (1 record). | No |

## Reporting Caveats

- Store 7 (`store_id = 7`) has 0 out-of-range temperature readings; logged excursions exist exclusively in `store_id = 3` (1) and `store_id = 4` (1).
- The `temperature_excursions` and `corrective_actions` tables contain 0 rows; out-of-range events must be queried directly from `temperature_readings` (1,088 total rows).
- Sanitation coverage spans 2026-08-01 through 2026-08-17, corresponding to 62 rows in `ops_mart_food_safety_daily`.
- Formal inspections list 1 event in `health_inspections` (2026-08-10 10:00:00) with 3 records in `inspection_findings`.