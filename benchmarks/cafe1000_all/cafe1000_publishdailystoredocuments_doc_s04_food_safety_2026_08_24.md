# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | Record in `temperature_readings` where temperature breaches safe holding boundaries. |
| Sanitation Check | Operational hygiene checklist verification logged in `sanitation_checks`. |
| Temperature Excursion | Sustained breach requiring incident escalation; logged in `temperature_excursions`. |

## Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 3` AND `is_out_of_range = TRUE`. Store s04 equals 1 out of 1,537 system readings.
- **Cold Holding Compliance** = COUNT(`reading_id`) WHERE `temp_c` ≤ 4.4 ÷ COUNT(`reading_id`); evaluated per refrigeration unit.
- **Hot Holding Compliance** = COUNT(`reading_id`) WHERE `temp_c` ≥ 60.0 ÷ COUNT(`reading_id`); evaluated per hot holding unit.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`); benchmark threshold is 1.00 (100%).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged. 384 records across chain. | Yes |
| `MISSED` | Required sanitation check window elapsed without submission. | No |
| `PASS` | Temperature reading falls strictly within safe holding parameters. | Yes |
| `FAIL` | Temperature reading out of range; Store s04 has 1 recorded occurrence. | No |

## Reporting Caveats

- Store s04 is tracked under `store_id = 3` with 1 out-of-range temperature event; system-wide `temperature_excursions` remains at 0 rows due to quick recovery.
- Network-wide sanitation monitoring records 384 completed checks across the active window of 2026-08-01 through 2026-08-24.
- External verification includes 1 recorded record in `health_inspections` (2026-08-10) generating 3 entries in `inspection_findings` (2026-08-11).
- Daily aggregated reporting in `ops_mart_food_safety_daily` populates 140 rows spanning 2026-08-12 to 2026-08-23.