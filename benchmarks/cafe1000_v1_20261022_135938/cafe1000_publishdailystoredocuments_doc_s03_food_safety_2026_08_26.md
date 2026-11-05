# Store s03 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-26 across chain operations; system totals record 1,665 rows in `temperature_readings` and 416 rows in `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration storage logged in `temperature_readings`. |
| Hot Holding | Heated display and staging monitoring logged in `temperature_readings`. |
| Sanitation Check | Scheduled store cleanliness audit recorded in `sanitation_checks`. |
| Excursion | Any reading falling outside defined safe refrigeration or hot holding bounds. |

## 2. Metrics

- **Refrigeration Excursion Count** = COUNT(`reading_id`) WHERE `temp_value` > 40.0 AND `unit_type = 'refrigeration'` from `temperature_readings`.
- **Hot Holding Excursion Count** = COUNT(`reading_id`) WHERE `temp_value` < 140.0 AND `unit_type = 'hot_holding'` from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`check_id`) from `sanitation_checks`.
- **Daily Food Safety Coverage** = COUNT(DISTINCT `reading_date`) logged in `ops_mart_food_safety_daily` against operational calendar days.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Scheduled inspection not performed within window. | No |
| `PENDING` | Check open or awaiting shift manager sign-off. | No |
| `FLAGGED` | Temperature reading out of specification requiring intervention. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range events must be queried directly from `temperature_readings` by threshold.
- `ops_mart_food_safety_daily` covers 2026-08-12 through 2026-08-25 (166 rows chain-wide); earlier August dates require base table queries.
- Zero food safety summary rows post on select dates (2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26) in `view_food_safety_log_summary_*`.
- Simulation timestamp is 2026-08-26 15:30:00; intra-day logs for 2026-08-26 remain partial.