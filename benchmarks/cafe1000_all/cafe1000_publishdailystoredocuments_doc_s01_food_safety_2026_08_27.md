# Store Food Safety Log & Monitoring Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration temperature log in `temperature_readings` target ≤ 41°F. |
| Hot Holding | Warming temperature log in `temperature_readings` target ≥ 135°F. |
| Sanitation Check | Scheduled hygiene and cleanliness check stored in `sanitation_checks` (432 total records). |
| Out-of-Range Event | Temperature entry outside prescribed food safety boundaries. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Excursion** = `temperature_readings.reading_value` > 41°F where `equipment_type = 'refrigeration'`.
- **Hot Holding Excursion** = `temperature_readings.reading_value` < 135°F where `equipment_type = 'hot_holding'`.
- **Out-of-Range Reading Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Recorded: Store 7 has 1; Store 8 has 1.
- **Completed Sanitation Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks` (432 completed across 2026-08-01 to 2026-08-27).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation task within regulatory limits. | Yes |
| `FAIL` | Out-of-range temperature or missed sanitation standard. | No |
| `COMPLETED` | Fully executed sanitation checklist; verified by shift lead. | Yes |

## 4. Reporting Caveats

- Out-of-range temperature readings are present only for `store_id` 7 (1 count) and `store_id` 8 (1 count); Store s01 reports zero excursions.
- Formal tracking tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events must be queried directly from `temperature_readings` or daily views.
- `sanitation_checks` covers the operational window 2026-08-01 to 2026-08-27 with 432 rows total.
- Daily aggregation table `ops_mart_food_safety_daily` contains 178 rows starting from 2026-08-12 through 2026-08-26.