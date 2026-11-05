# Store Food Safety Log Summary — Reference Guide

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged record in `temperature_readings` tracking refrigeration or hot holding equipment units (768 total rows). |
| Sanitation Check | Routine sanitation task recorded in `sanitation_checks` (192 total rows, 2026-08-01 to 2026-08-12). |
| Out of Range | Equipment temperature reading exceeding specified holding safety thresholds. |

## 2. Metric Formulas & Thresholds

- **Out of Range Count** = `COUNT(reading_id)` where temperature is outside specified limits. Logged counts: `store_id = 1` (1), `store_id = 2` (1), `store_id = 4` (1), `store_id = 7` (1).
- **Sanitation Check Completion** = `COUNT(check_id)` in `sanitation_checks`; exactly 192 completed tasks across all stores between 2026-08-01 and 2026-08-12.
- **Excursion Escalation Rate** = `COUNT(excursion_id)` from `temperature_excursions` divided by out-of-range readings; currently evaluates to 0.00% (0 rows in `temperature_excursions`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `IN_RANGE` | Holding temperature within safe operating bounds. | Yes |
| `OUT_OF_RANGE` | Holding temperature deviation observed (4 total occurrences). | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` contains 0 rows; date 2026-08-07 must be handled as missing in daily safety reporting.
- `temperature_excursions` has 0 rows logged despite 4 out-of-range events across stores 1, 2, 4, and 7.
- Store 2 (`store_id = 2`) logged 1 out-of-range temperature reading and has 33 `pos_s02_z_reports` records in the window.
- The single chain inspection logged in `health_inspections` occurred at `2026-08-10 10:00:00` with 3 corresponding rows in `inspection_findings` on 2026-08-11.