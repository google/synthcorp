# Store s02 Food Safety Log Reference

Operational reference for refrigeration, hot holding monitoring, and sanitation checks across stores, specifically tracking `store_id = 6` (Store s02).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading exceeding cold holding (max 41°F) or hot holding (min 135°F) thresholds in `temperature_readings`. |
| Sanitation Check | Documented operational hygiene log logged in `sanitation_checks` across scheduled dayparts. |
| Excursion Event | Sustained out-of-range temperature requiring logging in `temperature_excursions` and corrective escalation. |
| Health Inspection | Official regulatory evaluation recorded in `health_inspections` with detailed line citations in `inspection_findings`. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 6` AND (`temp_f` > 41.0 FOR refrigeration OR `temp_f` < 135.0 FOR hot holding); evaluates to 1 event for Store s02.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled across 288 network rows between 2026-08-01 and 2026-08-18.
- **Inspection Finding Severity** = COUNT(`finding_id`) FROM `inspection_findings` grouped by `health_inspections.inspection_id` (single inspection logged on 2026-08-10 10:00:00 with 3 findings on 2026-08-11).

## 3. Status Encodings

| Stored value | Meaning | Counts in compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within acceptable holding range. | Yes |
| `FAIL` | Out-of-range temperature reading requiring immediate action. | No |
| `COMPLETED` | Sanitation procedure fully executed and signed off. | Yes |
| `MISSED` | Required sanitation check window elapsed without logging. | No |

## 4. Reporting Caveats

- Store s02 (`store_id = 6`) has exactly 1 out-of-range temperature record out of 1,152 network readings in `temperature_readings`.
- `temperature_excursions` and `corrective_actions` contain 0 rows; isolated out-of-range readings are logged directly in `temperature_readings` without triggering secondary excursion rows.
- Daily aggregation views (`view_food_safety_log_summary_YYYY_MM_DD`) return 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15 due to pipeline suppression.
- `ops_mart_food_safety_daily` contains 74 mart rows covering the window 2026-08-12 through 2026-08-17.