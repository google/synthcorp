# Store s06 Food Safety Log Summary

Food safety monitoring covering refrigeration, hot holding, and sanitation checks across the 2026-08-01 through 2026-08-04 operational window.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Storage monitored via `temperature_readings` targeting temperatures ≤ 41°F. |
| Hot Holding | Cooked food holding monitored via `temperature_readings` targeting temperatures ≥ 135°F. |
| Out of Range | Any logged reading where monitored temperature breaches operational safety limits. |
| Sanitation Check | Scheduled store sanitization verification recorded in `sanitation_checks`. |

## Metrics and Thresholds

- **Cold Holding Safety** = `temp_value` ≤ 41.0°F read from `temperature_readings.temp_value`.
- **Hot Holding Safety** = `temp_value` ≥ 135.0°F read from `temperature_readings.temp_value`.
- **Out of Range Count** = `COUNT(*)` WHERE `is_out_of_range = true` in `temperature_readings`. Chain totals: store_id 3 (1), store_id 4 (1), store_id 7 (1), store s06 / store_id 6 (0).
- **Completed Sanitation Rate** = `COUNT(check_id)` FROM `sanitation_checks` WHERE `status = 'COMPLETED'`; 64 total checks across all stores.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified. | Yes |
| `PASS` | Temperature reading falls within safe food thresholds. | Yes |
| `OUT_OF_RANGE` | Excursion logged (1 each for store_id 3, 4, 7; 0 for store s06). | No |
| `PENDING` | Scheduled check not yet logged. | No |

## Reporting Caveats

- Store s06 had 0 out-of-range temperature readings across all 256 chain-wide `temperature_readings`.
- Out-of-range counts were confined to store_id 3 (1 count), store_id 4 (1 count), and store_id 7 (1 count).
- The `temperature_excursions` table contains 0 rows; readings breaching limits did not trigger separate excursion entity rows.
- Daily summary records are partitioned across `view_food_safety_log_summary_2026_08_01` (2 rows), `2026_08_02` (1 row), `2026_08_03` (1 row), and `2026_08_04` (3 rows).