# Store s04 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding Check | Monitoring refrigeration units logged in `temperature_readings`; target threshold ≤ 41°F. |
| Hot Holding Check | Monitoring warming equipment logged in `temperature_readings`; target threshold ≥ 135°F. |
| Sanitation Check | Daily facility sanitation verification logged in `sanitation_checks` (352 total rows). |
| Out of Range | Reading where logged temperature breaches critical cold or hot limits. |

## 2. Bespoke Metrics and Thresholds

- **Out-of-Range Frequency** = `COUNT(reading_id)` WHERE reading breaches holding limits in `temperature_readings`. Benchmark is 0 breaches; Store 4 (`store_id = 4`) has 1 out-of-range reading, and Store 2 (`store_id = 2`) has 1 out-of-range reading.
- **Refrigeration Safety Limit** = `temp_value` ≤ 41.0°F from `temperature_readings.temp_value`. Readings above 41.0°F trigger an out-of-range flag.
- **Hot Holding Safety Limit** = `temp_value` ≥ 135.0°F from `temperature_readings.temp_value`. Readings below 135.0°F trigger an out-of-range flag.
- **Sanitation Log Volume** = `COUNT(*)` FROM `sanitation_checks` WHERE `store_id = 4` across the operational window 2026-08-01 to 2026-08-22.

## 3. Status Encodings

| Stored value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `PASS` | Temperature reading within legal holding parameters. | Yes |
| `FAIL` | Out-of-range reading. Store 4 logged 1 occurrence; Store 2 logged 1 occurrence. | No |
| `COMPLETED` | Sanitation protocol fully executed and recorded in `sanitation_checks`. | Yes |

## 4. Reporting Caveats

- `store_id = 4` and `store_id = 2` each register exactly 1 out-of-range reading across all 1,409 global rows in `temperature_readings`.
- `temperature_excursions` and `corrective_actions` contain 0 rows in the database; isolated out-of-range readings did not escalate to excursion status.
- Operational sanitation verification spans 352 records across 2026-08-01 through 2026-08-22.
- Pre-aggregated table `ops_mart_food_safety_daily` contains 118 rows covering 2026-08-12 to 2026-08-21.