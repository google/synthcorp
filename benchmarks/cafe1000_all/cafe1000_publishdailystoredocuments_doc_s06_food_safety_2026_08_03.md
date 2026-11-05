# Store s06 Food Safety Log Summary

Operational food safety monitoring reference for Store s06 (`store_id = 8`), covering refrigeration, hot holding, and sanitation checks across 2026-08-01 to 2026-08-03.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled temperature checks for reach-in and walk-in cold storage units in `temperature_readings`. |
| Hot Holding Log | Operational temperature verification for heated serving units in `temperature_readings`. |
| Sanitation Check | Task checklist entries recording shift sanitization completion in `sanitation_checks`. |
| Out of Range | An equipment temperature reading breaching safe cold or hot preservation thresholds. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 8` AND `is_out_of_range = TRUE`. Store s06 recorded exactly 1 out-of-range event.
- **Cold Holding Threshold** = `temperature` ≤ 41.0°F logged from refrigeration `equipment`.
- **Hot Holding Threshold** = `temperature` ≥ 135.0°F logged from hot holding `equipment`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), tracking against scheduled shifts (48 network-wide checks across 2026-08-01 to 2026-08-03).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading meets safe preservation thresholds. | Yes |
| `OUT_OF_RANGE` | Temperature breached safe limit; logs excursion alert. 1 record for Store 8. | No |
| `COMPLETED` | Sanitation audit finished and verified by shift lead. | Yes |
| `MISSED` | Scheduled sanitation interval closed without task entry. | No |

## 4. Reporting Caveats

- Store s06 corresponds to database identifier `store_id = 8`; filtering food safety views by store string `s06` requires mapping to integer `8`.
- Network-wide logs contain 192 total rows in `temperature_readings` and 48 rows in `sanitation_checks` between 2026-08-01 and 2026-08-03.
- Daily aggregation views capture food safety logs via `view_food_safety_log_summary_2026_08_01` (2 rows), `view_food_safety_log_summary_2026_08_02` (1 row), and `view_food_safety_log_summary_2026_08_03` (1 row).
- Out-of-range sensor alerts mirror into `iot_alerts` (6 total network records) without altering primary ticket or POS sales pipelines.