# Store s04 Food Safety Log Reference

Summary of refrigeration, hot holding monitoring, and sanitation checks across the 2026-08-01 to 2026-08-05 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Warming equipment monitoring recorded in `temperature_readings`. |
| Sanitation Check | Scheduled hygiene and facility inspection logged in `sanitation_checks`. |
| Out of Range | Temperature reading failing food safety threshold limits. |

## 2. Bespoke Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `temp_value` exceeds critical limits. Target threshold is 0.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`). Target is 1.0 (100%).
- **Refrigeration Threshold** = Mandatory ceiling of 41°F evaluated on `temp_value` for cold storage equipment.
- **Hot Holding Threshold** = Mandatory floor of 135°F evaluated on `temp_value` for hot holding equipment.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified. | Yes |
| `IN_RANGE` | Equipment reading within legal safety margins. | Yes |
| `OUT_OF_RANGE` | Excursion exceeding temperature boundaries. | No |

## 4. Reporting Caveats

- Out-of-range temperature readings across the network total 3 events: `store_id` 1 (1 count), `store_id` 2 (1 count), and `store_id` 8 (1 count). Store s04 recorded 0 out-of-range readings.
- The reporting window covers 2026-08-01 through 2026-08-05 15:30:00, comprising 320 `temperature_readings` and 80 `sanitation_checks` system-wide.
- Daily summary row counts in `view_food_safety_log_summary_*` fluctuate by date: 2 rows on 2026-08-01, 1 row each on 2026-08-02 and 2026-08-03, and 3 rows each on 2026-08-04 and 2026-08-05.