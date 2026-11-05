# Store s07 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged record in `temperature_readings` monitoring cold refrigeration or hot holding equipment units. |
| Sanitation Check | Task record in `sanitation_checks` tracking completed store cleaning and hygiene protocols. |
| Out of Range | Reading where logged temperature falls outside prescribed minimum or maximum safety boundaries. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-range reading count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` (or reading outside target bounds); evaluated for store 5 at threshold = 0 excursions (actual: `out_of_range_count` = 1).
- **Completed sanitation check volume** = COUNT(`check_id`) WHERE `status = 'completed'` across operational inspection cycles.
- **Holding compliance rate** = 1.0 − (COUNT(`reading_id` WHERE `is_out_of_range = 1`) ÷ COUNT(`reading_id`)) over the reporting window.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `completed` | Sanitation check performed and certified. | Yes |
| `in_range` | Temperature reading within refrigeration/holding limits. | Yes |
| `out_of_range` | Temperature excursion recorded (`store_id = 5` has 1 count). | No |
| `missed` | Scheduled log interval omitted without logged measurements. | No |

## 4. Reporting Caveats

- System dataset contains 128 total `temperature_readings` and 32 `sanitation_checks` spanning 2026-08-01 to 2026-08-02.
- Store identifier `store_id = 5` logged exactly 1 out-of-range temperature event (`out_of_range_count: 1`).
- Food safety summary views are partitioned daily: `view_food_safety_log_summary_2026_08_01` contains 2 rows and `view_food_safety_log_summary_2026_08_02` contains 1 row.
- Explicit incident log tables (`incident_reports`, `temperature_excursions`, and `corrective_actions`) hold 0 rows; deviations must be read directly from `temperature_readings`.