# Store s03 Food Safety Log Summary

Operational reference for refrigeration, hot holding temperature monitoring, and sanitation checks across Store s03.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment logged in `temperature_readings`; target safe band 33°F–40°F. |
| Hot Holding | Warming equipment logged in `temperature_readings`; target holding threshold ≥ 135°F. |
| Sanitation Check | Surface, equipment, and station cleaning verification logged in `sanitation_checks`. |
| Out of Range | Any logged temperature observation in `temperature_readings` exceeding compliance boundaries. |

## Metrics and Thresholds

- **Cold Holding Breach Rate** = COUNT(`reading_id`) WHERE `equipment_type = 'refrigeration'` AND (`reading_value < 33.0` OR `reading_value > 40.0`) ÷ COUNT(`reading_id`).
- **Hot Holding Breach Rate** = COUNT(`reading_id`) WHERE `equipment_type = 'hot_holding'` AND `reading_value < 135.0` ÷ COUNT(`reading_id`).
- **Daily Sanitation Compliance** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), reading `sanitation_checks`; threshold is 1.00 daily.
- **Excursion Incident Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`, reading `temperature_readings`.

## Status Encodings

| Stored value | Meaning | Food safety compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed, verified, and signed off. | Yes |
| `PENDING` | Check scheduled but not yet logged or submitted. | No |
| `OUT_OF_RANGE` | Equipment reading breached safe holding thermal thresholds. | No |
| `PASS` | Inspection or sanitation parameter meets standard. | Yes |

## Reporting Caveats

- Network-wide `temperature_readings` totals 960 rows and `sanitation_checks` totals 240 rows (2026-08-01 through 2026-08-15); explicit table `temperature_excursions` has 0 rows.
- Daily summary views show 0 records on specific dates: `view_food_safety_log_summary_2026_08_07` (0 rows), `view_food_safety_log_summary_2026_08_13` (0 rows), and `view_food_safety_log_summary_2026_08_15` (0 rows).
- Downstream table `ops_mart_food_safety_daily` records 38 rows and only covers the operational window 2026-08-12 to 2026-08-14.
- While store s03 generated 1,134 transactions in `pos_s03_tickets`, table `corrective_actions` contains 0 rows despite single health inspection findings (3 rows on 2026-08-11).