# Store s03 Food Safety Log Summary

Refrigeration, hot holding, and sanitation audit tracking across the operational period (2026-08-01 to 2026-08-27).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Recorded temperature entry in `temperature_readings` for refrigeration or hot holding units. |
| Sanitation Check | Executed cleaning and sanitizing inspection logged in `sanitation_checks`. |
| Excursion | Logged temperature reading exceeding operational compliance boundaries. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Threshold** = `temperature_readings.temp_value` ≤ 41.0°F for refrigeration equipment.
- **Hot Holding Threshold** = `temperature_readings.temp_value` ≥ 135.0°F for hot holding units.
- **Out of Range Count** = `COUNT(*)` from `temperature_readings` where temperature breaches safe holding boundaries. Store s03 logged 0 out-of-range readings.
- **Sanitation Completion Total** = `COUNT(*)` from `sanitation_checks` (432 completed checks across network).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Reading or task completed within regulatory tolerances. | Yes |
| `FAIL` | Reading or sanitation checklist breached operating limits. | No |
| `OUT_OF_RANGE` | Equipment reading logged beyond holding range. | No |

## 4. Reporting Caveats

- System-wide `temperature_readings` totals 1,729 rows; only two excursions are recorded: Store 7 (`out_of_range_count`: 1) and Store 8 (`out_of_range_count`: 1). Store s03 maintained zero excursions.
- A total of 432 `sanitation_checks` were completed between 2026-08-01 and 2026-08-27.
- Aggregated daily food safety records in `ops_mart_food_safety_daily` total 178 rows, tracking operations between 2026-08-12 and 2026-08-26.
- A single formal inspection is logged in `health_inspections` on 2026-08-10, yielding 3 items in `inspection_findings` on 2026-08-11.