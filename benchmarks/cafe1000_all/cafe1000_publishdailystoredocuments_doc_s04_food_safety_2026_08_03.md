# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration check | Temperature observation recorded in `temperature_readings` for cold storage units. |
| Hot holding check | Temperature observation recorded in `temperature_readings` for heated display units. |
| Sanitation check | Store cleaning and hygiene inspection logged in `sanitation_checks` (48 total rows). |
| Out-of-range event | Logged temperature reading exceeding cold limits or falling below hot holding limits. |

## Bespoke Metrics & Thresholds

- **Out-of-range count** = SUM(`is_out_of_range`) from `temperature_readings`; evaluated as `out_of_range_count = 1` for `store_id = 8`.
- **Sanitation completion rate** = COUNT(`sanitation_checks`) with completed status ÷ scheduled checks across the 2026-08-01 to 2026-08-03 operational window.
- **Cold holding critical ceiling** = Maximum threshold of 41.0°F logged in `temperature_readings.reading_value`; values above 41.0°F trigger out-of-range flags.
- **Hot holding critical floor** = Minimum threshold of 135.0°F logged in `temperature_readings.reading_value`; values below 135.0°F trigger out-of-range flags.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and logged within shift window. | Yes |
| `IN_RANGE` | Temperature reading falls within safe operational tolerances. | Yes |
| `OUT_OF_RANGE` | Reading violates safety boundaries (1 reading recorded for `store_id = 8`). | No |
| `MISSED` | Scheduled log interval passed without a recorded entry. | No |

## Reporting Caveats

- Systemwide tables record 192 rows in `temperature_readings` and 48 rows in `sanitation_checks` between 2026-08-01 and 2026-08-03.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows; incidents do not produce formal excursion logs automatically.
- Daily aggregation views contain 2 rows in `view_food_safety_log_summary_2026_08_01`, 1 row in `view_food_safety_log_summary_2026_08_02`, and 1 row in `view_food_safety_log_summary_2026_08_03`.
- Store s04 monitoring targets `store_id = 8` where exactly 1 out-of-range reading is documented.