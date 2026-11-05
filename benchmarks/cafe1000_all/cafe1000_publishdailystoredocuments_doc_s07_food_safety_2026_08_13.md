# Store s07 Food Safety Log Reference

Operational monitoring for store s07 covering refrigeration, hot holding, and sanitation checks across the 2026-08-01 to 2026-08-13 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Storage unit logged in `temperature_readings` targeting temperature ≤ 41.0°F. |
| Hot Holding | Storage unit logged in `temperature_readings` targeting temperature ≥ 135.0°F. |
| Sanitation Check | Station inspection row recorded in `sanitation_checks`. |
| Food Safety Summary | Pre-aggregated daily log in `view_food_safety_log_summary_*` and `ops_mart_food_safety_daily`. |

## 2. Metrics & Thresholds

- **Cold Holding Excursion** = `temperature_readings.temp_value` > 41.0°F for refrigeration equipment at `store_id = 's07'`.
- **Hot Holding Excursion** = `temperature_readings.temp_value` < 135.0°F for hot holding equipment at `store_id = 's07'`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) total from `sanitation_checks`.
- **Daily Food Safety Compliance** = Evaluated in `ops_mart_food_safety_daily` (13 rows enterprise-wide, latest date 2026-08-12); requires zero uncorrected excursions.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation protocol executed and signed off. | Yes |
| `MISSED` | Scheduled sanitation interval unfulfilled. | No |
| `PASS` | Temperature reading falls within regulatory limits. | Yes |
| `FAIL` | Temperature reading out of range (requires re-check). | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range events must be derived directly from `temperature_readings` (832 estate rows) or the daily views.
- Daily food safety views `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows; an empty view indicates ungenerated rollups, not zero checks.
- Enterprise sanitation tracking covers 208 rows in `sanitation_checks` between 2026-08-01 and 2026-08-13; join on `store_id = 's07'` before aggregating.
- One formal health inspection is logged on 2026-08-10 10:00:00 (`health_inspections`), linked to 3 findings in `inspection_findings` dated 2026-08-11.