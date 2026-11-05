# Store s08 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitoring logged in `temperature_readings`. |
| Hot Holding | Heated display and storage monitoring logged in `temperature_readings`. |
| Sanitation Check | Store cleanliness and hygiene inspection logged in `sanitation_checks`. |
| Out of Range | Temperature reading exceeding refrigeration limits or falling below hot holding limits. |

## Metrics and Thresholds

- **Cold Holding Violation** = `temperature_readings.temperature_f > 41.0` for refrigeration units.
- **Hot Holding Violation** = `temperature_readings.temperature_f < 135.0` for hot holding equipment.
- **Store Excursion Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Across the network, `store_id = 1` recorded 2, `store_id = 6` recorded 1, and Store s08 (`store_id = 8`) recorded 0.
- **Sanitation Compliance Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks; operational target is 1.0.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check inspected and signed off. | Yes |
| `MISSED` | Sanitation check not logged within the operational shift window. | No |
| `FLAGGED` | Temperature reading outside safe storage thresholds. | No |

## Reporting Caveats

- Out-of-range logs network-wide cite only `store_id: 1` (2 readings) and `store_id: 6` (1 reading); Store s08 maintained zero excursions.
- The system contains 1,217 `temperature_readings` and 304 `sanitation_checks` spanning 2026-08-01 through 2026-08-19.
- Aggregated table `ops_mart_food_safety_daily` contains 85 rows covering 2026-08-12 through 2026-08-18; queries for earlier August dates must scan base logs directly.
- Partitioned daily flash views (`view_food_safety_log_summary_YYYY_MM_DD`) hold between 0 and 4 rows per business date.