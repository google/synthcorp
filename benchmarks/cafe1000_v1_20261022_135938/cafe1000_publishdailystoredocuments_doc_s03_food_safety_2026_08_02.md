# Store s03 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Unit refrigeration monitored in `temperature_readings` to maintain safe cold food temps. |
| Hot Holding | Warming equipment monitored in `temperature_readings` to ensure minimum holding temps. |
| Sanitation Check | Periodic store hygiene review logged in `sanitation_checks`. |
| Out of Range Reading | Logged temperature metric breaching equipment operational limits. |

## 2. Bespoke Metrics and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 5` AND (`reading_temp` > `max_temp` OR `reading_temp` < `min_temp`); strictly 1 reading for Store s03 (`store_id = 5`).
- **Completed Sanitation Check Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` in `sanitation_checks`; evaluates completed audits against 32 systemwide recorded rows.
- **Excursion Incident Escalation Rate** = COUNT(`excursion_id`) FROM `temperature_excursions` ÷ `out_of_range_count`; currently 0.0 (0 rows in `temperature_excursions`).

## 3. Status and Classification Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `NORMAL` | Temperature reading within designated operational thresholds. | Yes |
| `OUT_OF_RANGE` | Reading violated safe thermal thresholds (1 instance for `store_id = 5`). | No |

## 4. Reporting Caveats

- Store s03 maps directly to `store_id = 5`; queries must filter on `store_id = 5` when evaluating log entries across 128 total `temperature_readings`.
- Store s03 logged exactly 1 out-of-range temperature event (`out_of_range_count = 1`), but `temperature_excursions` and `corrective_actions` remain at 0 rows.
- Aggregate daily audits are partitioned across distinct daily views: `view_food_safety_log_summary_2026_08_01` (2 rows) and `view_food_safety_log_summary_2026_08_02` (1 row).
- All 32 rows in `sanitation_checks` span solely from 2026-08-01 to 2026-08-02; do not query dates outside this operational window.