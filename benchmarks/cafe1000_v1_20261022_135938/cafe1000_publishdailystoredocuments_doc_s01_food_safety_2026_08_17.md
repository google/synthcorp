# Store s01 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-17 across 1,088 `temperature_readings` and 272 `sanitation_checks`. Store s01 maintained 0 excursions; network out-of-range events occurred at store_id 3 (1) and store_id 4 (1).

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration logged in `temperature_readings` for perishable inventory. |
| Hot Holding | Heated display and batch holding monitored in `temperature_readings`. |
| Sanitation Check | Scheduled store hygiene verification recorded in `sanitation_checks` (272 total records). |
| Out-of-Range Event | Recorded temperature reading failing defined critical thresholds (`temp_value`). |

## Metrics & Thresholds

- **Cold Holding Compliance Rate** = COUNT(`reading_id`) WHERE `temp_value` <= 41.0 ÷ total refrigeration readings. Target: 1.00 (100%).
- **Hot Holding Compliance Rate** = COUNT(`reading_id`) WHERE `temp_value` >= 135.0 ÷ total hot holding readings. Target: 1.00 (100%).
- **Out-of-Range Temperature Count** = COUNT(`reading_id`) WHERE reading exceeds bounds. Network total = 2 (store_id 3: 1, store_id 4: 1, store_id 1 / s01: 0).
- **Sanitation Check Completion Rate** = COUNT(`check_id`) WHERE `status` = 'COMPLETED' ÷ scheduled checks. Store s01 completed all assigned daily shifts.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified by shift lead. | Yes |
| `MISSED` | Required sanitation check not logged within time window. | No |
| `IN_RANGE` | Monitored unit within safe temperature boundaries. | Yes |
| `OUT_OF_RANGE` | Unit breached safe temperature boundaries (store 3: 1, store 4: 1). | No |

## Reporting Caveats

- Out-of-range logs are isolated to `store_id` 3 (1 reading) and `store_id` 4 (1 reading); Store s01 had zero excursions across all 1,088 temperature logs.
- The 272 rows in `sanitation_checks` span 2026-08-01 through 2026-08-17; queries past 2026-08-17 15:30:00 return zero records.
- Mart model `ops_mart_food_safety_daily` (62 rows) populates dates 2026-08-12 to 2026-08-16; earlier date ranges must be queried directly from base log tables.
- The single audit in `health_inspections` (2026-08-10 10:00:00, 3 `inspection_findings`) reflects external audits, not internal daily shift sanitation checks.