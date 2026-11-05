# Store s03 Food Safety Log Reference

Operational window 2026-08-01 to 2026-08-25: 1,601 records in `temperature_readings` and 400 records in `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration log | Temperature record in `temperature_readings` evaluating chilled storage units. |
| Hot holding log | Temperature record in `temperature_readings` tracking heated service units. |
| Sanitation check | Store cleaning and hygiene verification logged in `sanitation_checks`. |
| Temperature excursion | A log where `reading_value` falls outside required holding safety thresholds. |

## 2. Bespoke Metrics

- **Out-of-range count** = `COUNT(*)` FROM `temperature_readings` WHERE `reading_value` breaches target bounds; standard operational threshold is 0.
- **Sanitation completion total** = `COUNT(*)` FROM `sanitation_checks` WHERE `status = 'COMPLETED'`; total across all stores is 400.
- **Store s03 excursion rate** = `COUNT(*)` WHERE `store_id = 3` AND `is_out_of_range = 1` ÷ total readings for store 3.

## 3. Status and Out-of-Range Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified | Yes |
| `IN_RANGE` | Temperature complies with food safety tolerances | Yes |
| `OUT_OF_RANGE` | Temperature deviation logged; requires corrective action | No |

| Store ID | Out of range count | Monitored unit impact |
| --- | --- | --- |
| `1` | 1 | Holding excursion |
| `3` | 1 | Store s03 holding excursion |
| `6` | 1 | Holding excursion |

## 4. Reporting Caveats

- Out-of-range events are strictly limited to `store_id` 1 (1 count), `store_id` 3 (1 count), and `store_id` 6 (1 count); all remaining stores have 0 excursions.
- Daily food safety logs are staged in views from `view_food_safety_log_summary_2026_08_01` through `view_food_safety_log_summary_2026_08_25`.
- Audit history contains 1 record in `health_inspections` (2026-08-10) with 3 citations in `inspection_findings` (2026-08-11).
- Operational rollups in `ops_mart_food_safety_daily` total 153 rows covering 2026-08-12 to 2026-08-24.