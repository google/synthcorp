# Store s08 Food Safety Log Summary

Operational reference for refrigeration, hot holding monitoring, and completed sanitation checks across retail locations as of 2026-08-28 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged record in `temperature_readings` (1,793 total rows) tracking cold refrigeration and hot holding units. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (448 total rows, window 2026-08-01 to 2026-08-28). |
| Out of Range Reading | A temperature entry breaching critical food safety thresholds, triggering corrective escalation. |
| Daily Safety Summary | Aggregated store-day status stored in `ops_mart_food_safety_daily` (189 rows, active 2026-08-12 to 2026-08-27). |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Threshold**: Reading out of range when `temperature_readings.temperature` > 41.0°F for cold storage units.
- **Hot Holding Threshold**: Reading out of range when `temperature_readings.temperature` < 135.0°F for hot food holding units.
- **Excursion Incident Count**: `SUM(out_of_range_count)` grouped by `store_id`; across monitored logs, store 2 has 1 excursion and store 6 has 1 excursion. Store s08 maintains 0 out-of-range excursions.
- **Sanitation Completion Rate**: `COUNT(sanitation_checks.check_id)` ÷ target required audits per store daypart.

## 3. Monitored Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `store_id = 2` | Retail location with 1 logged out-of-range temperature reading. | No (Flagged) |
| `store_id = 6` | Retail location with 1 logged out-of-range temperature reading. | No (Flagged) |
| `store_id = 8` | Store s08 with 0 out-of-range excursions across active monitoring. | Yes |
| `completed` | Sanitation inspection passed and recorded in `sanitation_checks`. | Yes |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07`, `2026_08_13`, `2026_08_15`, `2026_08_20`, `2026_08_23`, and `2026_08_26` contain 0 rows due to daily archive generation latency.
- Sanitation checks span exactly 2026-08-01 through 2026-08-28 with 448 total completed checks across 26 stores.
- Enterprise food safety mart table `ops_mart_food_safety_daily` is populated only from 2026-08-12 through 2026-08-27 (189 rows); query raw `temperature_readings` for dates outside this window.
- Store s08 operates in `America/Los_Angeles`; daily view partitions split on local calendar midnight.