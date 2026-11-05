# Store s02 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring across operational stores through 2026-08-05 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings`. Target <= 41°F. |
| Hot Holding | Warming equipment monitoring logged in `temperature_readings`. Target >= 135°F. |
| Sanitation Check | Daily facility hygiene and sanitization task logged in `sanitation_checks`. |
| Out of Range | Any log where recorded temperature violates equipment target thresholds. |

## Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(*) from `temperature_readings` where temperature exceeds cold target (> 41°F) or falls below hot target (< 135°F).
- **Store Out-of-Range Incidents**: Store 1 (`store_id = 1`) = 1; Store 2 (`store_id = 2`) = 1; Store 8 (`store_id = 8`) = 1.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks` where completed = true) ÷ total scheduled checks; exactly 80 total records completed across the network.
- **Total Logged Temperature Inspections** = COUNT(*) from `temperature_readings`; exactly 320 records logged between 2026-08-01 and 2026-08-05.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `1` | Store 1 temperature excursion logged (`out_of_range_count = 1`). | No |
| `2` | Store 2 temperature excursion logged (`out_of_range_count = 1`). | No |
| `8` | Store 8 temperature excursion logged (`out_of_range_count = 1`). | No |

## Reporting Caveats

- `sanitation_checks` contains exactly 80 records from 2026-08-01 to 2026-08-05; all 80 represent completed checks.
- Zero records exist in `temperature_excursions`, `corrective_actions`, `health_inspections`, and `inspection_findings`; excursions are tracked directly within `temperature_readings` and daily summary views.
- Out-of-range counts specifically aggregate to 1 for store 1, 1 for store 2, and 1 for store 8.
- Daily summaries are captured in `view_food_safety_log_summary_2026_08_01` (2 rows), `view_food_safety_log_summary_2026_08_02` (1 row), `view_food_safety_log_summary_2026_08_03` (1 row), `view_food_safety_log_summary_2026_08_04` (3 rows), and `view_food_safety_log_summary_2026_08_05` (3 rows).