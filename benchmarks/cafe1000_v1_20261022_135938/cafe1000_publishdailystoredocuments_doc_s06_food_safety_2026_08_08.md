# Store s06 Food Safety Log Summary

Operational evaluation for Store s06 refrigeration, hot holding, and sanitation logs across the monitoring window 2026-08-01 to 2026-08-08 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Point-in-time sensor or manual probe record logged in `temperature_readings` (512 total chain rows). |
| Out-of-Range Reading | Temperature excursion outside safe food-holding parameters requiring supervisor verification. |
| Sanitation Check | Daily facility sanitation protocol tracked in `sanitation_checks` (128 total chain rows). |
| Food Safety Summary | Daily rollup of unit checks stored across `view_food_safety_log_summary_YYYY_MM_DD`. |

## Bespoke Formulas and Thresholds

- **Out-of-Range Frequency** = SUM(`out_of_range_count`) grouped by `store_id`. Store s06 logged 0 deviations; Store 1 logged 1, and Store 8 logged 1.
- **Refrigeration Holding Threshold** = `temperature_readings.temperature` ≤ 41.0°F for active cold storage units.
- **Hot Holding Threshold** = `temperature_readings.temperature` ≥ 135.0°F for active hot food holding equipment.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ scheduled checks; exactly 128 checks completed chain-wide across 8 days.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified by shift lead (128 records in `sanitation_checks`). | Yes |
| `PASS` | Holding temperature within safe operating range (510 of 512 `temperature_readings`). | Yes |
| `OUT_OF_RANGE` | Holding temperature violated cold or hot safe limits (2 total readings: store 1 and store 8). | No |

## Reporting Caveats

- Store s06 maintained zero out-of-range readings; the two recorded chain excursions were isolated to `store_id = 1` (1 count) and `store_id = 8` (1 count).
- Zero records exist in `temperature_excursions` and `corrective_actions`; all excursion tracking relies directly on `temperature_readings` and daily summary views.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries rolling up the weekly window must source base tables for 2026-08-07 to avoid gaps.
- Active equipment inventory covers 120 units across 20 stores; queries must join on `equipment.store_id` = 6 to isolate Store s06 hardware.