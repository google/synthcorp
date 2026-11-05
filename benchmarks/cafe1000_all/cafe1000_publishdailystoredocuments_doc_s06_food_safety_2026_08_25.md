# Store s06 Food Safety Log Summary

Operational reference for refrigeration, hot holding monitoring, and completed sanitation checks across retail locations through 2026-08-25.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | A `temperature_readings` record falling outside safe food handling limits (refrigeration > 40°F, hot holding < 140°F). |
| Completed Sanitation Check | A verified inspection logged in `sanitation_checks` during scheduled store dayparts. |
| Excursion Incident | Critical deviation requiring corrective action logged in `incident_reports` or equipment maintenance tickets. |

## 2. Food Safety Metrics & Out-of-Range Readings

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Across network monitoring, Store s01 (`store_id: 1`), Store s03 (`store_id: 3`), and Store s06 (`store_id: 6`) each logged exactly 1 out-of-range excursion (`out_of_range_count: 1`).
- **Network Temperature Volume** = 1,601 total logged rows in `temperature_readings` spanning 2026-08-01 through 2026-08-25.
- **Sanitation Completion Total** = 400 completed checks in `sanitation_checks` between 2026-08-01 and 2026-08-25.
- **Equipment Incidents** = 49 total incidents logged in `incident_reports`; only 3 active `maintenance_work_orders` open across all facilities.

## 3. Store Safety Log Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `store_id = 6` | Store s06 operational unit; logged 1 temperature reading out of range. | Yes |
| `store_id = 1` | Store s01 operational unit; logged 1 temperature reading out of range. | Yes |
| `store_id = 3` | Store s03 operational unit; logged 1 temperature reading out of range. | Yes |
| `completed` | Finished and verified record in `sanitation_checks` (400 rows total). | Yes |

## 4. Reporting Caveats

- On dates 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23, daily summary views (`view_food_safety_log_summary_*`) contain 0 rows due to batch ingestion delays.
- A single official inspection was recorded in `health_inspections` on 2026-08-10 at 10:00:00, producing 3 rows in `inspection_findings`.
- Store s06 POS ticket volume (2,012 tickets, $23,274.10 gross revenue) remained uninterrupted during its isolated temperature excursion event.