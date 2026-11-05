# Store s08 Food Safety Log Reference

Operational monitoring covers chain-wide food safety logs from 2026-08-01 through 2026-08-15 15:30:00, comprising 960 rows in `temperature_readings` and 240 rows in `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage monitored to suppress bacterial growth; logged in `temperature_readings`. |
| Hot Holding | Heated storage maintaining cooked food readiness; logged in `temperature_readings`. |
| Sanitation Check | Periodic sanitization audit performed by store staff; stored in `sanitation_checks`. |
| Excursion | A reading breaching target limits; logged in raw sensor tables even if `temperature_excursions` has 0 rows. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Excursion Rate** = COUNT(`reading_id`) WHERE `reading_value` > 41.0°F AND `equipment_type` = 'refrigeration' ÷ total refrigeration readings from `temperature_readings`. Upper limit is 41.0°F.
- **Hot Holding Excursion Rate** = COUNT(`reading_id`) WHERE `reading_value` < 135.0°F AND `equipment_type` = 'hot_holding' ÷ total hot holding readings from `temperature_readings`. Lower limit is 135.0°F.
- **Sanitation Check Completion Rate** = COUNT(`check_id`) WHERE `status` = 'COMPLETED' ÷ COUNT(`check_id`) from `sanitation_checks`. Target threshold is 1.0 (100% per shift).
- **Inspection Finding Severity Count** = COUNT(`finding_id`) from `inspection_findings` linked to `health_inspections`. Target is 0.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature or check meets designated critical limits. | Yes |
| `FAIL` | Out-of-range temperature or failed sanitary condition. | No |
| `COMPLETED` | Sanitation routine verified and signed off. | Yes |
| `MISSED` | Required log omitted during scheduled shift window. | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; out-of-range temperatures must be calculated directly from `temperature_readings` (960 rows).
- Daily safety views (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- `ops_mart_food_safety_daily` contains 38 rows and covers only dates from 2026-08-12 to 2026-08-14.
- Health inspection data reflects exactly 1 event on 2026-08-10 10:00:00 with 3 records in `inspection_findings` dated 2026-08-11.