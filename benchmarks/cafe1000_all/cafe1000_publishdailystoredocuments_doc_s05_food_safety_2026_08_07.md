# Store s05 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Point-in-time equipment reading in `temperature_readings` (448 system rows). |
| Sanitation Check | Station hygiene log entry stored in `sanitation_checks` (112 system rows). |
| Out of Range | Temperature reading failing cold refrigeration or hot holding limits. |
| Excursion Record | Formal incident logged in `temperature_excursions` (0 system rows). |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Hold Threshold**: Safe cold storage is ≤ 40.0°F logged in `temperature_readings.temperature`.
- **Hot Holding Threshold**: Safe hot holding is ≥ 140.0°F logged in `temperature_readings.temperature`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`.
- **Excursion Incident Total** = COUNT(`excursion_id`) from `temperature_excursions` (0 records across 2026-08-01 to 2026-08-07).

## 3. Status Encodings

| Stored value | Meaning | Counts in compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check finished and verified. | Yes |
| `PENDING` | Sanitation check scheduled or awaiting sign-off. | No |
| `PASS` | Temperature reading within defined tolerance limits. | Yes |
| `FAIL` | Temperature reading out of safe operational range. | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows through the 2026-08-07 15:30:00 simulation timestamp.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; daily food safety summary aggregations finalize after end-of-day store closing.
- Food safety log views from 2026-08-01 through 2026-08-06 capture 13 total store-day rows across all locations (2 on 08-01, 1 on 08-02, 1 on 08-03, 3 on 08-04, 3 on 08-05, 3 on 08-06).
- Store s05 POS data spans 514 tickets and 12 z-reports through 2026-08-06; intraday monitoring for 2026-08-07 remains open in transactional logs.