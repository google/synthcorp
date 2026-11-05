# Store s04 Food Safety Log Summary

Operational food safety monitoring reference for refrigeration, hot holding, and sanitation checks across the 2026-08-01 to 2026-08-10 window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated equipment storage logged in `temperature_readings` (threshold ≤ 41°F). |
| Hot Holding | Heated product monitoring logged in `temperature_readings` (threshold ≥ 135°F). |
| Sanitation Check | Shift cleanliness and disinfection audit recorded in `sanitation_checks`. |
| Out of Range | Equipment temperature reading exceeding safety tolerances. |

## 2. Bespoke Metrics & Thresholds

- **Temperature Excursion Count** = COUNT(`reading_id`) WHERE (`reading_type` = 'refrigeration' AND `temp_value` > 41.0) OR (`reading_type` = 'hot_holding' AND `temp_value` < 135.0).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status` = 'COMPLETED' ÷ COUNT(`check_id`).

## 3. Status Encodings & Store Excursions

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified | Yes |
| `MISSED` | Sanitation check scheduled but not logged | No |
| `IN_RANGE` | Reading within safe holding boundaries | Yes |
| `OUT_OF_RANGE` | Critical excursion requiring corrective action | No |

Out-of-range temperature counts across all 640 `temperature_readings` rows:
- `store_id 2`: 1 out-of-range count
- `store_id 5`: 1 out-of-range count
- `store_id 6`: 1 out-of-range count
- `store_id 8`: 1 out-of-range count
- `store_id 4` (s04): 0 out-of-range counts

## 4. Reporting Caveats

- Store s04 recorded 0 out-of-range readings; all 4 network excursions occurred in stores 2, 5, 6, and 8.
- The `sanitation_checks` table contains exactly 160 completed log records spanning 2026-08-01 through 2026-08-10 15:30:00.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; daily summary queries must handle missing records for that calendar date.