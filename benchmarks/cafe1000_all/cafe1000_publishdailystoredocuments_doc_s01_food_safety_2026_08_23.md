# Store s01 Food Safety Log Summary

Operational audit reference for refrigeration, hot holding, sanitation logging, and inspection compliance across store s01.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment tracking logged in `temperature_readings`. |
| Hot Holding | Heated storage monitoring recorded in `temperature_readings`. |
| Sanitation Check | Recurring cleanliness and chemical concentration audits in `sanitation_checks`. |
| Inspection Finding | Regulatory notice recorded under `inspection_findings` linked to `health_inspections`. |

## 2. Bespoke Metrics & Thresholds

- **Temperature Excursion Flag** = CASE WHEN `temp_f` < `min_temp_f` OR `temp_f` > `max_temp_f` THEN 1 ELSE 0 END from `temperature_readings`. Cold target <= 41.0°F, hot target >= 135.0°F.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `is_completed = 1` ÷ NULLIF(COUNT(`check_id`), 0) from `sanitation_checks`. Operational standard is 1.00 (100%).
- **Excursion Resolution Rate** = COUNT(`finding_id`) WHERE `status = 'RESOLVED'` ÷ NULLIF(COUNT(`finding_id`), 0) from `inspection_findings`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading within legal parameter bounds. | Yes |
| `EXCURSION` | Reading out of designated holding range. | No |
| `COMPLETED` | Sanitation check performed and logged. | Yes |
| `MISSED` | Scheduled sanitation task not submitted within shift window. | No |

## 4. Reporting Caveats

- Out-of-range events must be calculated directly from `temperature_readings` (1,473 rows); table `temperature_excursions` contains 0 rows.
- Daily food safety summary views (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Sanitation checks log 368 total system rows between 2026-08-01 and 2026-08-23; filter by `store_id = 's01'` to isolate local compliance.
- Exactly 1 health inspection is recorded on 2026-08-10 10:00:00 generating 3 inspection findings logged on 2026-08-11; table `corrective_actions` contains 0 rows.