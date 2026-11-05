# Store s08 Food Safety Log Summary

Operational food safety monitoring log for Store 8 (`store_id = 8`) covering refrigeration, hot holding temperature monitoring, and sanitation completions through simulation timestamp 2026-08-03 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A `temperature_readings` record exceeding equipment operating thresholds; Store 8 has `out_of_range_count = 1`. |
| Sanitation Check | A verified inspection logged in `sanitation_checks` (48 system-wide rows logged 2026-08-01 to 2026-08-03). |
| Temperature Excursion | A sustained breach logged in `temperature_excursions` (currently 0 rows in database). |
| Corrective Action | Remediation protocol logged in `corrective_actions` following a critical breach (currently 0 rows). |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) WHERE `store_id = 8` AND (`reading_temp` < `min_temp` OR `reading_temp` > `max_temp`); Store 8 equals 1 reading.
- **Sanitation Check Completion Rate** = COUNT(`check_id`) WHERE `store_id = 8` AND `status = 'COMPLETED'` / COUNT(`scheduled_check_id`); baseline requires 100% completion across all operating shifts.
- **Refrigeration Holding Threshold** = Maximum allowed temperature of 41.0°F for cold storage units recorded in `temperature_readings.reading_temp`.
- **Hot Holding Threshold** = Minimum allowed temperature of 135.0°F for warming units recorded in `temperature_readings.reading_temp`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and fully documented. | Yes |
| `MISSED` | Scheduled sanitation task omitted during shift. | No |
| `IN_RANGE` | Equipment temperature within safe operational limits. | Yes |
| `OUT_OF_RANGE` | Unit temperature outside cold/hot holding boundaries. | No |

## 4. Reporting Caveats

- `temperature_excursions` has 0 rows despite Store 8 recording `out_of_range_count = 1`; isolated out-of-range readings do not escalate to an excursion unless duration criteria are met.
- System-wide food safety logs contain 192 `temperature_readings` rows and 48 `sanitation_checks` rows spanning 2026-08-01 through 2026-08-03.
- Daily aggregation views (`view_food_safety_log_summary_2026_08_01`, `_02`, and `_03`) consolidate store-level variance; Store 8 appears only when variance or specific summary logs are generated.
- `corrective_actions` contains 0 rows across all stores as of 2026-08-03 15:30:00.