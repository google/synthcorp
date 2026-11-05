# Store s05 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation audit tracking across the simulation window ending 2026-08-23 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Unit | Cold storage holding perishable dairy and food inventories below 41.0°F. |
| Hot Holding Unit | Equipment maintaining heated items at or above 135.0°F. |
| Temperature Excursion | An out-of-range observation flagged in `temperature_readings`. |
| Sanitation Check | Scheduled store hygiene protocol logged in `sanitation_checks`. |

## 2. Metrics & Thresholds

- **Cold Holding Excursion** = `temperature_readings.reading_value` > 41.0°F for refrigeration equipment.
- **Hot Holding Excursion** = `temperature_readings.reading_value` < 135.0°F for hot holding equipment.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks.
- **Store Out-of-Range Count** = COUNT(`temperature_readings.reading_id`) evaluated against equipment safe range bounds for store `s05`.

## 3. Status Encodings

| Stored Value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `MISSED` | Required sanitation check was skipped or not recorded. | No |
| `PASS` | Temperature observed within safe operating range. | Yes |
| `FAIL` | Out-of-range temperature recorded; requires mitigation. | No |

## 4. Reporting Caveats

- The dedicated `temperature_excursions` table has 0 rows; all out-of-range events must be queried directly from `temperature_readings` (1,473 rows chain-wide).
- Chain-wide sanitation audits comprise 368 rows in `sanitation_checks` spanning 2026-08-01 through 2026-08-23.
- Daily summary views (`view_food_safety_log_summary_YYYY_MM_DD`) return 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Chain regulatory records show 1 health inspection on 2026-08-10 10:00:00 and 3 inspection findings on 2026-08-11; table `corrective_actions` contains 0 rows.