# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated unit temperature monitoring tracked in `temperature_readings`. |
| Hot Holding | Heated display and storage temperature monitoring tracked in `temperature_readings`. |
| Sanitation Check | Facility hygiene verification logged in `sanitation_checks` (320 records). |
| Excursion | Out-of-range thermal event recorded in `temperature_excursions` (0 records). |

## Metric Formulas and Thresholds

- **Out-of-range rate** = COUNT(`reading_id` WHERE `is_out_of_range = true`) ÷ COUNT(`reading_id`) from `temperature_readings`; 0 excursions recorded across 1,281 total readings.
- **Completed sanitation checks** = COUNT(`check_id`) from `sanitation_checks`; exactly 320 records logged between 2026-08-01 and 2026-08-20.
- **Daily safety coverage** = COUNT(`record_id`) from `ops_mart_food_safety_daily`; 98 rows logged between 2026-08-12 and 2026-08-19.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check finalized and logged. | Yes |
| `IN_SPEC` | Holding reading within range across 1,281 entries in `temperature_readings`. | Yes |
| `EXCURSION` | Reading out of parameter; tracked in `temperature_excursions` (0 rows). | No |

## Reporting Caveats

- `temperature_excursions` contains 0 rows; no out-of-range refrigeration or hot holding readings exist in the excursion log.
- Daily food safety views (`view_food_safety_log_summary_*`) return 0 rows for dates 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- Exactly 1 external health inspection occurred on 2026-08-10 10:00:00, producing 3 records in `inspection_findings` on 2026-08-11.
- `corrective_actions` contains 0 rows despite the 3 inspection findings logged.