# Store s08 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitored via `temperature_readings` to maintain safe chill thresholds. |
| Hot Holding | Warming equipment monitored via `temperature_readings` to maintain safe heat thresholds. |
| Sanitation Check | Routine hygiene task tracked in `sanitation_checks` (416 chain-wide records, 2026-08-01 to 2026-08-26). |
| Excursion | Out-of-range reading flagged for corrective intervention; recorded in `temperature_excursions` (0 rows). |

## Metrics and Thresholds

- **Out-of-Range Reading Rate** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` ÷ COUNT(`reading_id`) from `temperature_readings`. Across 1,665 total readings, 0 excursions are logged in `temperature_excursions`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) from `sanitation_checks` (416 total scheduled events).
- **Inspection Finding Count** = COUNT(`finding_id`) from `inspection_findings`. Chain-wide volume is 3 records (dated 2026-08-11) stemming from 1 health inspection on 2026-08-10 10:00:00.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off. | Yes |
| `MISSED` | Scheduled sanitation window elapsed without verification. | No |
| `IN_SPEC` | Temperature reading within refrigeration or hot holding limit. | Yes |
| `OUT_OF_SPEC` | Reading breached target threshold; triggers immediate alert. | No |

## Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows; any out-of-range events must be queried directly from `temperature_readings`.
- Summary view `view_food_safety_log_summary_*` records zero entries on certain operational dates (2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26).
- Aggregated table `ops_mart_food_safety_daily` contains 166 rows covering only 2026-08-12 through 2026-08-25; dates prior to 2026-08-12 must be aggregated directly from `sanitation_checks` and `temperature_readings`.
- A single health inspection exists in `health_inspections` on 2026-08-10 with 3 follow-up rows in `inspection_findings` on 2026-08-11.