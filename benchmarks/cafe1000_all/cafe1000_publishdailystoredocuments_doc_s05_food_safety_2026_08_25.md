# Store s05 Food Safety Log Reference

Operational monitoring window: 2026-08-01 to 2026-08-25. Ground truth records: 1,601 `temperature_readings`, 400 `sanitation_checks`, and 153 `ops_mart_food_safety_daily` entries.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Chilled storage unit temperature logged in `temperature_readings`. Standard threshold is ≤ 40.0°F. |
| Hot Holding Log | Cooked holding unit temperature logged in `temperature_readings`. Standard threshold is ≥ 140.0°F. |
| Excursion | A `temperature_readings` record falling outside acceptable holding boundaries. |
| Sanitation Check | Task record in `sanitation_checks` tracking completed station cleaning and chemical sanitizing. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Temperature Count** = COUNT(`reading_id`) WHERE (`equipment_type = 'refrigeration'` AND `temp_f > 40.0`) OR (`equipment_type = 'hot_holding'` AND `temp_f < 140.0`). Network totals: store 1 = 1, store 3 = 1, store 6 = 1, and store 5 = 0.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`. Total across all locations is 400 records.
- **Critical Excursion Flag** = 1 when `out_of_range_count > 0` within a single operating day in `ops_mart_food_safety_daily`; 0 otherwise.

## 3. Status Encodings

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `PASS` | Temperature reading meets threshold bounds. | Yes |
| `OUT_OF_RANGE` | Reading breached cold/hot limits. Triggers equipment check. | No |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `INCOMPLETE` | Sanitation log entry missing required supervisor sign-off. | No |

## 4. Reporting Caveats

- Store 5 (`store_id = 5`) maintains 0 out-of-range temperature readings; out-of-range queries only return positive counts for `store_id` values 1, 3, and 6 (1 incident each).
- All 400 `sanitation_checks` records reflect completed audits; do not outer join to `ops_mart_task_compliance` (table currently has 0 rows).
- Only 1 health inspection exists across all stores (`health_inspections` = 1 row on 2026-08-10 with 3 `inspection_findings` rows on 2026-08-11).