# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding monitoring captured in `temperature_readings`. |
| Hot Holding Log | Heated unit monitoring captured in `temperature_readings`. |
| Sanitation Check | Shift cleanliness inspection logged in `sanitation_checks`. |
| Food Safety Summary | Daily operational compliance view aggregated in `ops_mart_food_safety_daily`. |

## Metrics & Thresholds

- **Out-of-Range Rate** = `COUNT(reading_id WHERE is_out_of_range = true) / COUNT(reading_id)` from `temperature_readings` (960 total system rows).
- **Sanitation Completion Rate** = `COUNT(check_id WHERE is_completed = true) / COUNT(check_id)` from `sanitation_checks` (240 total system rows across 2026-08-01 to 2026-08-15).
- **Excursion Variance** = `reading_temp - threshold_temp` from `temperature_readings`; unresolved formal incidents log to `temperature_excursions` (currently 0 rows).

## Status Encodings

| Stored Value | Meaning | Counts in Summary |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure executed and signed off. | Yes |
| `PENDING` | Scheduled check awaiting employee sign-off. | No |
| `OUT_OF_RANGE` | Equipment reading breached safe refrigeration or hot holding threshold. | Yes |
| `NORMAL` | Equipment reading within safe temperature holding parameters. | Yes |

## Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events must be queried directly from `temperature_readings`.
- Store views `view_food_safety_log_summary_*` reflect 0 summary rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- Formal regulatory records contain exactly 1 event in `health_inspections` (2026-08-10 10:00:00) with 3 rows in `inspection_findings` (2026-08-11).
- Operating window runs 2026-08-01 to 2026-08-15 under `America/Los_Angeles` timezone.