# Store s07 Food Safety Log Summary

Food safety monitoring across refrigeration, hot holding, and sanitation logs for operational period 2026-08-01 through 2026-08-03.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings`. |
| Hot Holding | Heated holding cabinet monitoring logged in `temperature_readings`. |
| Sanitation Check | Daily facility checklist recorded in `sanitation_checks`. |
| Out of Range | Temperature reading failing mandated safety boundaries. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`. Evaluated as `out_of_range_count = 1` for `store_id = 8`.
- **Refrigeration Safe Limit** = `temperature_value` $\le 41.0^\circ\text{F}$ in `temperature_readings`.
- **Hot Holding Safe Limit** = `temperature_value` $\ge 135.0^\circ\text{F}$ in `temperature_readings`.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` across `sanitation_checks` (48 total rows systemwide).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified on schedule. | Yes |
| `PASS` | Temperature reading within allowable holding tolerance. | Yes |
| `FAIL` | Reading breached holding threshold; triggers excursion review. | No |
| `MISSED` | Scheduled inspection window elapsed without entry. | No |

## 4. Reporting Caveats

- Dataset spans 192 systemwide `temperature_readings` and 48 `sanitation_checks` between 2026-08-01 and 2026-08-03.
- `store_id = 8` registered exactly `out_of_range_count = 1`; all other logged readings remained within tolerance.
- Daily food safety views contain 2 rows for `view_food_safety_log_summary_2026_08_01`, 1 row for `2026_08_02`, and 1 row for `2026_08_03`.
- Tables `temperature_excursions`, `corrective_actions`, and `health_inspections` contain 0 rows in the simulation state.