# Store s02 Food Safety Log Reference

Food safety monitoring covering 2026-08-01 through 2026-08-11 tracks 704 `temperature_readings` and 176 `sanitation_checks` across refrigeration and hot holding equipment.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A record in `temperature_readings` where temperature breaches safe holding boundaries (`out_of_range_count = 1` for `store_id = 1`). |
| Sanitation Check | A completed hygiene inspection logged in `sanitation_checks`. |
| Excursion Event | A persistent deviation logged to `temperature_excursions` (currently 0 rows). |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`; evaluates to 1 for `store_id = 1`.
- **Refrigeration Limit** = Reading ≤ 40.0°F derived from `temperature_readings.temperature`; values > 40.0°F flag out-of-range.
- **Hot Holding Limit** = Reading ≥ 140.0°F derived from `temperature_readings.temperature`; values < 140.0°F flag out-of-range.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`); 176 of 176 checks completed (100%).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure executed and verified. 176 records. | Yes |
| `PASS` | Temperature reading within legal holding parameters. | Yes |
| `FAIL` | Temperature out of range (`out_of_range_count = 1`). | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` has 0 rows; automated logging views on 2026-08-07 return an empty summary set.
- `temperature_excursions` and `corrective_actions` contain 0 rows; physical deviations route via `iot_alerts` (22 rows) rather than excursion logs.
- Exactly 1 health inspection occurred on 2026-08-10 10:00:00 producing 3 `inspection_findings` records on 2026-08-11.
- In reporting views, store label `s02` maps directly to `store_id = 1`.