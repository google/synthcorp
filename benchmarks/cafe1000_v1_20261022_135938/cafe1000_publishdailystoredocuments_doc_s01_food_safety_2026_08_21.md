# Food Safety Log Summary & Monitoring Reference

System-wide food safety monitoring across 1,345 `temperature_readings` and 336 `sanitation_checks` logged between 2026-08-01 and 2026-08-21.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring requiring temperatures at or below 41°F. |
| Hot Holding | Heated storage monitoring requiring temperatures maintained at or above 135°F. |
| Sanitation Check | Scheduled shift-level sanitization log recorded in `sanitation_checks`. |
| Out of Range | Any temperature reading violating food safety holding thresholds. |

## Metric Formulas and Thresholds

- **Temperature Excursion Count** = `COUNT(reading_id)` from `temperature_readings` where `is_out_of_range = TRUE`. System total is 2 excursions: `store_id = 3` (`out_of_range_count = 1`) and `store_id = 8` (`out_of_range_count = 1`).
- **Sanitation Completion Total** = `COUNT(check_id)` from `sanitation_checks` where `status = 'COMPLETED'`. Total volume is 336 completed checks across all stores.
- **Store Out-of-Range Rate** = `COUNT(reading_id WHERE is_out_of_range = TRUE) / COUNT(reading_id)` evaluated per `store_id`. Store s01 (`store_id = 1`) maintained 0 out-of-range readings.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified. | Yes |
| `IN_RANGE` | Temperature within acceptable holding bounds. | Yes |
| `OUT_OF_RANGE` | Temperature exceeded critical control limits. | No |
| `MISSED` | Required log window closed without an entry. | No |

## Reporting Caveats

- Store s01 has zero recorded out-of-range temperatures; system excursions are isolated to `store_id = 3` (1 excursion) and `store_id = 8` (1 excursion).
- Daily safety view snapshots (`view_food_safety_log_summary_*`) returned 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- Exactly 1 formal health inspection occurred on 2026-08-10 (`health_inspections`), resulting in 3 logged entries in `inspection_findings` dated 2026-08-11.
- Sanitation tracking covers exactly 336 rows in `sanitation_checks` from 2026-08-01 through 2026-08-21 15:30:00.