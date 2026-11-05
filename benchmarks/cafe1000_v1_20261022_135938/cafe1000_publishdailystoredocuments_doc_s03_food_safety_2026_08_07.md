# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitoring logged in `temperature_readings`. |
| Hot Holding | Thermal holding station monitoring logged in `temperature_readings`. |
| Sanitation Check | Hygiene inspection recorded in `sanitation_checks`. |
| Temperature Excursion | Out-of-range event requiring mitigation in `temperature_excursions`. |

## Metric Formulas & Thresholds

- **Out-of-Range Reading Count** = COUNT(`reading_id`) FROM `temperature_readings` WHERE temperature deviates from holding parameters; resolves to `[]` (0 records; `temperature_excursions` has 0 rows across 448 total system readings).
- **Sanitation Check Completion Count** = COUNT(`check_id`) FROM `sanitation_checks` for store s03; 112 total records completed chain-wide between 2026-08-01 and 2026-08-07.
- **Daily Food Safety Summary Row Count** = COUNT(*) FROM `view_food_safety_log_summary_YYYY_MM_DD` (2 rows on 2026-08-01; 1 row on 2026-08-02; 1 row on 2026-08-03; 3 rows each on 2026-08-04, 2026-08-05, and 2026-08-06; 0 rows on 2026-08-07).

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off in `sanitation_checks`. | Yes |
| `NORMAL` | Equipment temperature reading confirmed within standard operational range. | Yes |
| `OUT_OF_RANGE` | Out-of-range temperature breach; currently `[]` (0 rows logged). | No |

## Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain exactly 0 rows through simulation timestamp 2026-08-07 15:30:00.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows due to partial-day logging cut-off at 15:30:00.
- Food safety checks operate alongside store s03 POS volumes (479 tickets, 1,072 line items, and 12 Z-reports from 2026-08-01 through 2026-08-06).
- All 112 chain sanitation checks are distributed across the 7-day operational window from 2026-08-01 to 2026-08-07.