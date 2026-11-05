# Store s01 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Active refrigeration monitoring recorded in `temperature_readings`. |
| Hot Holding | Heated display and serving temperature logged in `temperature_readings`. |
| Sanitation Check | Scheduled hygiene and chemical concentration task in `sanitation_checks`. |
| Excursion | Reading violating equipment minimum or maximum temperature thresholds. |

## Metric Formulas and Thresholds

- **Out of Range Readings** = COUNT(`reading_id`) FROM `temperature_readings` WHERE `temperature_f` < `min_temp_f` OR `temperature_f` > `max_temp_f`. Cold holding must not exceed 41°F; hot holding must remain ≥ 135°F.
- **Completed Sanitation Checks** = COUNT(`check_id`) FROM `sanitation_checks` WHERE `status = 'COMPLETED'`. Target is 100% completion across all operating shifts.
- **Daily Food Safety Score** = SUM(`compliant_checks`) ÷ COUNT(`total_checks`) tracked in `ops_mart_food_safety_daily`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified | Yes |
| `PASS` | Temperature reading within acceptable bounds | Yes |
| `FAIL` | Temperature excursion or failed sanitation checklist | No |
| `CORRECTED` | Deviation remediated immediately on shift | Yes |

## Reporting Caveats

- `temperature_excursions` contains 0 rows; calculate out-of-range events directly against `temperature_readings` (1,281 system records).
- Operational logging in `sanitation_checks` contains 320 total rows spanning 2026-08-01 to 2026-08-20.
- Daily food safety log summary views report 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- The reporting mart table `ops_mart_food_safety_daily` contains 98 records and only covers dates from 2026-08-12 through 2026-08-19.