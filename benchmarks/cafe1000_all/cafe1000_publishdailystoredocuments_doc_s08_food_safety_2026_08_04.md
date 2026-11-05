# Food Safety Log & Sanitation Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold-holding equipment audit stored in `temperature_readings` targeting $\le 41^\circ\text{F}$. |
| Hot Holding Log | Hot storage audit stored in `temperature_readings` targeting $\ge 135^\circ\text{F}$. |
| Sanitation Check | Periodic facility hygiene verification recorded in `sanitation_checks`. |
| Excursion | Any logged temperature breaching food safety target thresholds. |

## Metrics & Thresholds

- **Refrigeration Out-of-Range Count** = COUNT(`reading_id`) WHERE `temp_f > 41.0` AND `equipment_category = 'refrigeration'`.
- **Hot Holding Out-of-Range Count** = COUNT(`reading_id`) WHERE `temp_f < 135.0` AND `equipment_category = 'hot_holding'`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks; 64 total rows recorded across 2026-08-01 through 2026-08-04.
- **Store Excursion Frequency** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` grouped by `store_id`. Across 256 readings, excursions stand at: `store_id` 3 (1), `store_id` 4 (1), and `store_id` 7 (1).

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off. 64 rows. | Yes |
| `IN_RANGE` | Equipment temperature within safe holding limits. | Yes |
| `OUT_OF_RANGE` | Temperature exceeded critical control limits (3 total events). | No |

## Reporting Caveats

- Store s08 (`store_id = 8`) recorded 0 out-of-range temperature readings; out-of-range excursions occurred exclusively at `store_id` 3 (1), `store_id` 4 (1), and `store_id` 7 (1).
- `temperature_readings` contains exactly 256 rows and `sanitation_checks` contains exactly 64 rows across the operational window (2026-08-01 to 2026-08-04 15:30:00).
- `view_food_safety_log_summary` snapshot rows by date: 2026-08-01 (2 rows), 2026-08-02 (1 row), 2026-08-03 (1 row), and 2026-08-04 (3 rows).
- Equipment logs do not auto-generate maintenance work orders; `maintenance_work_orders` has 0 rows despite the 3 out-of-range excursions.