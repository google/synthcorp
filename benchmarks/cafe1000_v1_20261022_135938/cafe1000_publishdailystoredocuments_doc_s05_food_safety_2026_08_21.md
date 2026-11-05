# Store Food Safety Log Summary: s05 & Network Log Guide

Operational scope covers refrigeration, hot holding, and sanitation logs across 26 store locations as of 2026-08-21 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings` (1,345 total rows). |
| Hot Holding | Warming equipment monitoring recorded in `temperature_readings`. |
| Sanitation Check | Verification event logged in `sanitation_checks` (336 total rows, window 2026-08-01 to 2026-08-21). |
| Excursion Event | Temperature reading falling outside standard compliance thresholds. |

## Bespoke Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `temperature` < 33.0°F OR `temperature` > 41.0°F for refrigeration, or < 135.0°F for hot holding in `temperature_readings`. Store `store_id = 3` has 1 out-of-range event; store `store_id = 8` has 1 out-of-range event.
- **Store Sanitation Rate** = COUNT(`check_id`) FROM `sanitation_checks` per store; requires completion across each operational window.
- **Equipment Safety Pass Rate** = 1.0 − (COUNT(`reading_id` WHERE `out_of_range = true`) ÷ COUNT(`reading_id`)) evaluated against `equipment` (120 rows).

## Status Code & Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLIANT` | Reading within safe holding limits in `temperature_readings`. | Yes |
| `EXCURSION` | Reading out of range; flagged for corrective logging. | Yes |
| `PASS` | Completed sanitation verification in `sanitation_checks`. | Yes |
| `FAIL` | Incomplete or failed sanitation check requiring immediate re-wash. | No |

## Reporting Caveats

- Out-of-range counts specifically isolate `store_id: 3` (`out_of_range_count: 1`) and `store_id: 8` (`out_of_range_count: 1`); store `s05` registered 0 excursions.
- The `temperature_excursions` table has 0 rows; all excursion analysis must be queried directly from `temperature_readings` or `ops_mart_food_safety_daily` (107 rows).
- Only 1 official record exists in `health_inspections` (dated 2026-08-10 10:00:00) with 3 rows in `inspection_findings`.
- Daily safety snapshots `view_food_safety_log_summary_*` fluctuate daily (e.g., 2 rows on 2026-08-01, 0 rows on 2026-08-07, 2 rows on 2026-08-21).