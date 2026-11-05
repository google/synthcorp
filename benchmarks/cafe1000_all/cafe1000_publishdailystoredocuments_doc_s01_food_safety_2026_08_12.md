# Store s01 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` for refrigeration or hot holding equipment. |
| Out-of-Range Excursion | A reading exceeding cold storage limits or falling below hot holding thresholds. |
| Sanitation Check | Routine equipment and prep-station cleaning record logged in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) from `temperature_readings` WHERE `out_of_range = true`. Store 1 (`store_id = 1`) records 1 incident.
- **Sanitation Check Completion** = COUNT(`check_id`) from `sanitation_checks` WHERE `status = 'COMPLETED'`. Total chain log has 192 rows between 2026-08-01 and 2026-08-12.
- **Refrigeration Threshold** = Unit reading in `temperature` > 41.0°F flags an excursion.
- **Hot Holding Threshold** = Unit reading in `temperature` < 135.0°F flags an excursion.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading within regulatory limits. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safety limits (Store 1: 1, Store 2: 1, Store 4: 1, Store 7: 1). | No |
| `COMPLETED` | Sanitation task verified and completed (192 total rows in `sanitation_checks`). | Yes |
| `MISSED` | Scheduled sanitation interval omitted without verification. | No |

## 4. Reporting Caveats

- Out-of-range temperature excursions are isolated to 4 stores across the chain: `store_id` 1 (1 count), `store_id` 2 (1 count), `store_id` 4 (1 count), and `store_id` 7 (1 count).
- `temperature_readings` contains 768 total records across the network; store s01 has exactly 1 out-of-range event.
- Daily summary table `view_food_safety_log_summary_2026_08_07` contains 0 rows; do not treat missing dates as zero incidents without null-checking.
- One municipal health inspection occurred chain-wide on 2026-08-10 10:00:00 producing 3 inspection findings on 2026-08-11; do not mix internal store logs with external agency findings.