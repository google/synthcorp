# Store Food Safety Log Summary

Food safety monitoring across refrigeration, hot holding, and sanitation checks covers 576 total `temperature_readings` and 144 `sanitation_checks` logged between 2026-08-01 and 2026-08-09.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring for perishable ingredients. |
| Hot Holding | Temperature logging for prepared heated food held for service. |
| Out-of-Range | A reading breaching defined critical food safety limits. |
| Sanitation Check | Routine sanitation task logged in `sanitation_checks`. |

## 2. Bespoke Metrics and Thresholds

- **Out-of-Range Temperature Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Cites 1 out-of-range reading for `store_id = 4` and 2 out-of-range readings for `store_id = 5`.
- **Refrigeration Temperature Threshold** = Logged `reading_value` > 41.0°F triggers cold-holding out-of-range status.
- **Hot Holding Temperature Threshold** = Logged `reading_value` < 135.0°F triggers hot-holding out-of-range status.
- **Sanitation Log Completion Volume** = COUNT(`check_id`) from `sanitation_checks`; exactly 144 total checks completed across the estate.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within defined tolerance. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits (3 total events: store 4: 1, store 5: 2). | No |
| `COMPLETED` | Sanitation audit performed and recorded (144 rows logged). | Yes |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` tables contain 0 rows; all out-of-range events must be queried directly from `temperature_readings`.
- `store_id = 4` has 1 out-of-range reading and `store_id = 5` has 2 out-of-range readings; store s03 maintained zero out-of-range readings.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; food safety summary metrics for 2026-08-07 must be re-aggregated from raw transaction tables.
- Simulation state timestamp is 2026-08-09 15:30:00; readings post-dating this cutoff do not exist in the environment.