# Store s02 Food Safety Log Summary

Summary of refrigeration, hot holding monitoring, out-of-range temperature excursions, and sanitation checks across stores through 2026-08-17 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A reading in `temperature_readings` exceeding cold storage max or falling below hot holding min thresholds. |
| Sanitation Check | Routine sanitation task recorded in `sanitation_checks` (272 total simulation records, 2026-08-01 to 2026-08-17). |
| Inspection Finding | Deficiencies logged in `inspection_findings` following formal health visits (3 records logged on 2026-08-11). |

## 2. Metrics & Thresholds

- **Refrigeration Hold Threshold**: Reading must be $\le 41^\circ\text{F}$ from `temperature_readings.temperature`. Any higher value flags an excursion.
- **Hot Holding Threshold**: Reading must be $\ge 135^\circ\text{F}$ from `temperature_readings.temperature`.
- **Out of Range Count**: Count of records where temperature exceeds bounds. Logged counts: `store_id = 3` has 1 out-of-range reading; `store_id = 4` has 1 out-of-range reading.
- **Sanitation Completion Rate**: Completed checks divided by scheduled checks in `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Inspection or reading within acceptable operating ranges. | Yes |
| `FAIL` | Reading outside mandatory food safety thresholds. | No |
| `COMPLETE` | Logged sanitation check executed during shift. | Yes |
| `PENDING` | Check scheduled but verification signature missing. | No |

## 4. Reporting Caveats

- `temperature_readings` totals 1,088 rows (2026-08-01 to 2026-08-17), but daily rollups in `ops_mart_food_safety_daily` contain 62 rows covering only 2026-08-12 to 2026-08-16.
- Out-of-range counts specifically identify 1 excursion for `store_id = 3` and 1 excursion for `store_id = 4`.
- Health inspection data covers exactly 1 event in `health_inspections` (2026-08-10 10:00:00) with 3 line items in `inspection_findings` (2026-08-11).
- `temperature_excursions` table currently contains 0 rows; queries tracking out-of-range events must evaluate `temperature_readings` directly.