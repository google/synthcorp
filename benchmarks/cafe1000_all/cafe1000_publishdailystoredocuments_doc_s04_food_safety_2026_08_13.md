# Store s04 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-13. Food safety tracking across 20 store locations evaluates chain-wide monitoring in `temperature_readings` (832 rows), `sanitation_checks` (208 rows), and `ops_mart_food_safety_daily` (13 rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Chilled storage unit monitoring for dairy and perishable foods. |
| Hot Holding | Heated station monitoring maintaining safe serving temperatures. |
| Out of Range | Logged temperature reading exceeding upper or lower safety boundaries. |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Excursion** = `reading_temp` > 41.0°F from `temperature_readings` where `equipment_type = 'refrigeration'`.
- **Hot Holding Excursion** = `reading_temp` < 135.0°F from `temperature_readings` where `equipment_type = 'hot_holding'`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`.
- **Shift Safety Clearance** = Excursion count = 0 and `sanitation_checks.status = 'COMPLETED'` per store business date.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit performed and certified. | Yes |
| `PASS` | Temperature reading meets critical limit standards. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safety tolerances. | No |
| `MISSED` | Required log window closed without an inspection record. | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; extract out-of-range refrigeration and hot holding records directly from `temperature_readings`.
- `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows despite regular POS trade at Store s04 (1,048 tickets, 24 Z-reports).
- A single chain health inspection occurred 2026-08-10 10:00:00 with 3 records in `inspection_findings` on 2026-08-11; do not conflate regulatory findings with daily internal logs.
- Equipment calibrations and maintenance reference 120 units initialized 2026-07-15, with 16 water filter changes recorded on 2026-08-07.