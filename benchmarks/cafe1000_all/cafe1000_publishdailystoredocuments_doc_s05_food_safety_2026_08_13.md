# Store s05 Food Safety Log Summary

Operating window 2026-08-01 to 2026-08-13: 832 chain temperature readings and 208 sanitation checks tracked across retail stores.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding sensor monitoring in `temperature_readings`; target threshold is $\le$ 41.0°F. |
| Hot Holding Log | High-temp thermal monitoring in `temperature_readings`; target threshold is $\ge$ 135.0°F. |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks` (208 total network records). |
| Temperature Excursion | Readings breaching safe boundaries; logged when temperature falls outside specification. |

## Bespoke Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE (`reading_type` = 'refrigeration' AND `temp_f` > 41.0) OR (`reading_type` = 'hot_holding' AND `temp_f` < 135.0) from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status` = 'COMPLETED' $\div$ COUNT(`check_id`) from `sanitation_checks`; threshold target is 1.00.
- **Excursion Incident Total** = COUNT(`excursion_id`) from `temperature_excursions` (currently 0 rows chain-wide; breaches are evaluated directly on `temperature_readings`).

## Status & Category Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off | Yes |
| `MISSED` | Check not performed during scheduled shift | No |
| `IN_RANGE` | Reading within safe holding tolerances | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits | No |

## Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range analysis must query raw rows in `temperature_readings`.
- `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` return 0 rows due to daily ETL processing windows.
- The single network health inspection occurred on 2026-08-10 10:00:00 with 3 `inspection_findings` on 2026-08-11; these external records do not alter `ops_mart_food_safety_daily` aggregates.
- Store filter `store_id = 's05'` must be explicitly applied when joining `sanitation_checks` or `temperature_readings` to eliminate records from the other 19 store locations.