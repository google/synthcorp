# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration equipment temperature monitoring tracked in `temperature_readings`. |
| Hot Holding | Heated storage monitoring logged in `temperature_readings` to prevent bacterial growth. |
| Sanitation Check | Scheduled store cleanliness and hygiene inspection recorded in `sanitation_checks`. |
| Temperature Excursion | A reading exceeding designated safety thresholds; store_id 1 recorded `out_of_range_count = 1`. |

## Metric Formulas & Thresholds

- **Out-of-Range Reading Count** = COUNT(`temperature_readings.reading_id`) WHERE `temperature` outside operational bounds; store_id 1 registers exactly 1 out-of-range reading across the monitoring window.
- **Cold Holding Safety Limit** = Bound where `temperature_readings.temperature` must remain between 34.0°F and 40.0°F; flags out of range if > 41.0°F.
- **Hot Holding Safety Limit** = Bound where `temperature_readings.temperature` must register ≥ 135.0°F.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`sanitation_checks.check_id`); evaluated against 176 total checks across the estate.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading within certified bounds. | Yes |
| `FAIL` | Reading out of safe temperature limits (`out_of_range_count = 1`). | No |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Mandatory sanitation interval lapsed without completion record. | No |

## Reporting Caveats

- System-wide operational logs record 704 rows in `temperature_readings` and 176 rows in `sanitation_checks` between 2026-08-01 and 2026-08-11.
- While store_id 1 has 1 reading out of range (`out_of_range_count = 1`), table `temperature_excursions` contains 0 rows.
- Consolidated view `view_food_safety_log_summary_2026_08_07` contains 0 rows; daily summary pipeline did not persist logs for 2026-08-07.
- External audits show 1 row in `health_inspections` on 2026-08-10 10:00:00 with 3 rows logged in `inspection_findings` on 2026-08-11.