# Store s05 Food Safety Monitoring & Sanitation Reference

Food safety logs across 26 stores track refrigeration, hot holding, and sanitation tasks from 2026-08-01 through 2026-08-27 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Chilled equipment logged in `temperature_readings`; threshold ≤ 41°F. |
| Hot Holding | Warming equipment logged in `temperature_readings`; threshold ≥ 135°F. |
| Excursion | A `temperature_readings` event where recorded value breaches safety limits. |
| Sanitation Check | Scheduled store hygiene verification recorded in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Rate** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` ÷ COUNT(`reading_id`) from `temperature_readings`. Target is 0.00%.
- **Refrigeration Limit** = `temperature_f` ≤ 41.0°F from `temperature_readings` where `equipment_type = 'REFRIGERATION'`.
- **Hot Holding Limit** = `temperature_f` ≥ 135.0°F from `temperature_readings` where `equipment_type = 'HOT_HOLDING'`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`. Threshold is 100%.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and closed on schedule. | Yes |
| `MISSED` | Scheduled sanitation window elapsed without verification. | No |
| `IN_PROGRESS` | Checklist started but not submitted. | No |
| `FLAGGED` | Temperature reading outside safe parameters. | No |

## 4. Reporting Caveats

- Systemwide data records 1,729 `temperature_readings` and 432 completed `sanitation_checks` between 2026-08-01 and 2026-08-27.
- Out-of-range temperature excursions exist only for `store_id = 7` (1 event) and `store_id = 8` (1 event); Store s05 has 0 out-of-range readings.
- Aggregate table `ops_mart_food_safety_daily` contains 178 rows covering 2026-08-12 to 2026-08-26; intraday records for 2026-08-27 exist only in raw tables.
- Daily summary views (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26 due to batch settlement schedules.