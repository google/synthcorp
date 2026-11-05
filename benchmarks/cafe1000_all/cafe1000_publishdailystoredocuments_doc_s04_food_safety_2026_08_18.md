# Store s04 Food Safety Log Summary

Food safety monitoring reference for Store s04 (`store_id = 6`), covering refrigeration, hot holding readings, and sanitation checks through 2026-08-18 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage maintained at or below 40°F recorded in `temperature_readings`. |
| Hot Holding | Heated holding equipment maintained at or above 140°F recorded in `temperature_readings`. |
| Sanitation Check | Routine hygienic assessment logged in `sanitation_checks` (288 chain-wide rows). |
| Temperature Excursion | Measurement exceeding safe operating limits; tracked via log summaries and mart views. |

## 2. Metric Formulas

- **Out-of-Range Count** = `COUNT(*)` from `temperature_readings` where `reading_value` violates safe limits; for Store s04 (`store_id = 6`), `out_of_range_count` = 1.
- **Sanitation Completion Rate** = `COUNT(check_id)` from `sanitation_checks` ÷ scheduled quota; evaluated against 288 total records between 2026-08-01 and 2026-08-18.
- **Excursion Resolution Time** = `TIMESTAMPDIFF(MINUTE, logged_at, resolved_at)` from `temperature_readings`. Corrective action required if excursion duration exceeds 120 minutes.

## 3. Compliance Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLIANT` | Reading within safe temperature thresholds or check passed | Yes |
| `NON_COMPLIANT` | Out-of-range temperature reading requiring immediate review | No |
| `CORRECTED` | Remediation performed and documented within the operational window | Yes |
| `MISSED` | Required log window passed without recorded reading | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; out-of-range readings are isolated directly within `temperature_readings` (1,152 chain-wide rows) and aggregated in `ops_mart_food_safety_daily` (74 rows).
- Store s04 (`store_id = 6`) has exactly 1 out-of-range reading across the monitoring period 2026-08-01 to 2026-08-18.
- Chain-wide `health_inspections` records 1 inspection event on 2026-08-10 with 3 associated records in `inspection_findings` dated 2026-08-11.
- Food safety daily log views exist per date from `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_18`, with 0 summary rows logged on 2026-08-07, 2026-08-13, and 2026-08-15.