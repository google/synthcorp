# Store s05 Food Safety Log Summary

Operational logs for Store s05 (`store_id = 8`) covering refrigeration monitoring, hot holding compliance, and sanitation execution between 2026-08-01 and 2026-08-03.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` tracking refrigeration and hot holding equipment. |
| Sanitation Check | Task record in `sanitation_checks` validating scheduled station hygiene. |
| Out-of-Range Event | Temperature entry exceeding cold storage ceiling or falling below hot holding floor. |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` AND `store_id = 8`. Threshold is 0; Store s05 recorded 1 out-of-range event.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks`. Threshold is 1.0 (100%).
- **Refrigeration Threshold** = Temperature recorded in `temperature_readings.temp_value` must not exceed 40.0°F.
- **Hot Holding Threshold** = Temperature recorded in `temperature_readings.temp_value` must not fall below 140.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Required cleaning cycle skipped during shift. | No |
| `PASS` | Temperature reading within defined operational bounds. | Yes |
| `FAIL` | Temperature reading outside safe threshold bounds. | No |

## 4. Reporting Caveats

- Store s05 (`store_id = 8`) holds 1 out-of-range reading; all other checks across the 192 system temperature readings met parameters.
- Sanitation checks across the network total 48 completed records spanning 2026-08-01 to 2026-08-03.
- Table `temperature_excursions` contains 0 rows; excursion analysis must query `temperature_readings` directly.
- Aggregated summaries are partitioned across views `view_food_safety_log_summary_2026_08_01` (2 rows), `view_food_safety_log_summary_2026_08_02` (1 row), and `view_food_safety_log_summary_2026_08_03` (1 row).