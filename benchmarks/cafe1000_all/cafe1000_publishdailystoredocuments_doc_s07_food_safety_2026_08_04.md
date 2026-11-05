# Store s07 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | Sensor or manual temperature entry logged outside safe refrigeration or hot holding bounds. |
| Sanitation Check | Scheduled hygiene and cleanliness inspection record stored in `sanitation_checks`. |
| Food Safety Summary | Aggregated daily compliance record from `view_food_safety_log_summary_YYYY_MM_DD`. |

## 2. Metric Formulas & Thresholds

- **Out-of-Range Count** = COUNT(`temperature_readings`) WHERE `reading_value` outside target bounds; evaluated across 256 total readings from 2026-08-01 to 2026-08-04.
- **Sanitation Completion Volume** = COUNT(`sanitation_checks`) logged per store; total chain volume is 64 records between 2026-08-01 and 2026-08-04.
- **Excursion Incident Count** = COUNT(*) in `temperature_excursions`; threshold breach triggers corrective action (currently 0 rows chain-wide).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Sanitation check completed and meeting cleanliness criteria in `sanitation_checks`. | Yes |
| `IN_RANGE` | Reading within safe refrigeration or hot holding equipment thresholds. | Yes |
| `OUT_OF_RANGE` | Holding temperature reading out of safe parameter limits. | No |

## 4. Reporting Caveats

- `out_of_range_count` on 2026-08-04 is exactly 1 for `store_id = 7` (Store s07), 1 for `store_id = 3`, and 1 for `store_id = 4`.
- `view_food_safety_log_summary_2026_08_04` holds 3 rows matching the three stores with out-of-range readings; prior dates contain 2 rows (2026-08-01), 1 row (2026-08-02), and 1 row (2026-08-03).
- Both `temperature_excursions` and `corrective_actions` hold 0 rows, confirming no formal excursion workflows were logged despite the isolated out-of-range readings.
- Equipment monitoring is scoped across 120 total `equipment` items and 256 `temperature_readings` as of simulation timestamp 2026-08-04 15:30:00.