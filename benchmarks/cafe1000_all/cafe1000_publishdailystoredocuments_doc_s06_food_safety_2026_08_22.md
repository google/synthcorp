# Food Safety Log Monitoring Reference

System temperature and sanitation checks across 26 stores, covering 1,409 temperature readings and 352 sanitation checks between 2026-08-01 and 2026-08-22.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled equipment check tracking cold storage units from `temperature_readings`. |
| Hot Holding Log | Scheduled temperature tracking for heated display and holding equipment. |
| Sanitation Check | Task completion event recorded in `sanitation_checks` for station sanitization. |
| Temperature Excursion | A logged reading in `temperature_readings` exceeding critical safety thresholds. |

## Metric Formulas and Thresholds

- **Refrigeration Threshold**: Out of range if `temperature_readings.temp_value` > 41.0°F.
- **Hot Holding Threshold**: Out of range if `temperature_readings.temp_value` < 135.0°F.
- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Cites store_id 2 (1 reading) and store_id 4 (1 reading); store s06 logged 0 out-of-range readings.
- **Sanitation Completion Total** = COUNT(`sanitation_id`) from `sanitation_checks` across the window (352 total completed checks).

## Encodings and Categories

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off (352 rows in `sanitation_checks`). | Yes |
| `IN_RANGE` | Cold holding ≤ 41°F or hot holding ≥ 135°F (1,407 rows in `temperature_readings`). | Yes |
| `OUT_OF_RANGE` | Excursion recorded (2 rows total: store_id 2 has 1; store_id 4 has 1). | No |
| `MISSED` | Mandatory check not logged within shift window. | No |

## Reporting Caveats

- Store s06 has zero out-of-range readings across 1,775 tickets and all associated holding checks.
- Excursions network-wide are limited to store_id 2 (1 event) and store_id 4 (1 event).
- Table `ops_mart_food_safety_daily` contains 118 rows spanning 2026-08-12 through 2026-08-21.
- Table `temperature_excursions` contains 0 rows; excursions must be queried directly from `temperature_readings`.