# Food Safety Log Summary & Monitoring Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Storage unit monitoring logged to ensure refrigeration maintains items at or below 41°F. |
| Hot Holding | Storage unit monitoring logged to maintain prepared food items at or above 135°F. |
| Sanitation Check | Scheduled checklist log validating sanitizer chemical concentrations and station cleanliness. |
| Temperature Excursion | Any logged measurement in `temperature_readings` falling outside equipment operating limits. |

## 2. Metrics & Thresholds

- **Out-of-Range Count** = `COUNT(reading_id)` in `temperature_readings` where temperature is outside safe equipment boundaries. Cites `store_id = 1` (1 count) and `store_id = 4` (1 count).
- **Completed Sanitation Check Total** = `COUNT(*)` in `sanitation_checks` where verification is recorded; exactly 16 checks logged across stores on 2026-08-01.
- **Cold Holding Limit** = Equipment temperature > 40°F recorded in `temperature_readings` flags an out-of-range violation.
- **Hot Holding Limit** = Equipment temperature < 140°F recorded in `temperature_readings` flags an out-of-range violation.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection passed and signed off. 16 records on 2026-08-01. | Yes |
| `PASS` | Temperature reading falls within standard operational boundaries. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits (store 1: 1, store 4: 1). | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_01` yields exactly 2 rows tracking the out-of-range events for `store_id = 1` and `store_id = 4`.
- Store s08 logged 0 out-of-range temperature readings out of the 64 total records in `temperature_readings`.
- The `temperature_excursions` table contains 0 rows; excursion counts must be aggregated directly from `temperature_readings` or daily views.
- All 16 rows in `sanitation_checks` carry operational dates constrained to 2026-08-01.