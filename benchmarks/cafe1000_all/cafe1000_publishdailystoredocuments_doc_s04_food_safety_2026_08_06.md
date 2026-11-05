# Store s04 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment temperature monitoring for perishable goods. |
| Hot Holding | Heated storage monitoring ensuring items stay above safe heat limits. |
| Excursion | Any `temperature_readings` record falling outside prescribed safety limits. |
| Sanitation Check | Shift-based store cleanliness verification recorded in `sanitation_checks`. |

## 2. Metrics & Thresholds

- **Out-of-Range Temperature Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Systemwide operational logs record 3 excursions: `store_id` 3 (1), `store_id` 7 (1), and `store_id` 8 (1); Store s04 logged 0 excursions.
- **Sanitation Compliance Volume** = COUNT(`check_id`) in `sanitation_checks`; exactly 96 checks logged across the estate for 2026-08-01 through 2026-08-06.
- **Temperature Audit Volume** = Total records in `temperature_readings` (384 rows systemwide across refrigeration and hot holding units).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Check successfully performed and signed off. | Yes |
| `IN_PROGRESS` | Inspection opened during shift but not finalized. | No |
| `MISSED` | Required monitoring window passed without submission. | No |

## 4. Reporting Caveats

- Out-of-range counts during 2026-08-01 to 2026-08-06 are limited to `store_id` 3, 7, and 8 (1 each); queries filtering for Store s04 (`store_id` = 4) return 0 out-of-range rows.
- Daily snapshot views `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_06` contain aggregated daily partitions (ranging from 1 to 3 rows per day) and must not be queried without date scoping.
- 96 sanitation checks cover the entire store network over 6 days; Store s04 records must be filtered by store identifier.