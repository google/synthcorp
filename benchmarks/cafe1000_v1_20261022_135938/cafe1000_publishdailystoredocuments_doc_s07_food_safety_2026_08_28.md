# Store s07 Food Safety Log Summary

Operational reference for refrigeration, hot holding monitoring, and completed sanitation checks across corporate stores through 2026-08-28.

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A reading in `temperature_readings` falling outside defined safe operating limits. |
| Out of Range Count | Distinct count of temperature records where refrigeration > 41°F or hot holding < 135°F. |
| Sanitation Check | Routine cleanliness verification logged in `sanitation_checks` (448 total system records). |
| Inspection Finding | Deficiencies captured during official evaluations in `inspection_findings` (3 total records). |

## Bespoke Metrics & Thresholds

- **Refrigeration Threshold**: Logged temperature reading must be ≤ 41°F; values above this flag an excursion.
- **Hot Holding Threshold**: Logged temperature reading must be ≥ 135°F; values below this flag an excursion.
- **Out of Range Excursions**: Total records logged in `temperature_readings` (1,793 rows total across network); store 2 recorded 1 out-of-range incident, and store 6 recorded 1 out-of-range incident (`[{'store_id': 2, 'out_of_range_count': 1}, {'store_id': 6, 'out_of_range_count': 1}]`). Store s07 recorded 0 excursions.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks.check_id`) against daily scheduled tasks across operating days (2026-08-01 through 2026-08-28).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `PENDING` | Scheduled check awaiting employee sign-off. | No |
| `OUT_OF_RANGE` | Equipment temperature excursion requiring immediate corrective review. | No |
| `PASS` | Temperature reading within allowable holding ranges. | Yes |

## Reporting Caveats

- `temperature_readings` contains 1,793 total operational rows; only store 2 and store 6 have logged out-of-range readings (1 each).
- Store s07 logs completed sanitation checks across all 28 reporting days without excursion flags.
- `health_inspections` reflects 1 inspection event network-wide (2026-08-10 10:00:00) resulting in 3 total records in `inspection_findings`.
- `temperature_excursions` table contains 0 rows; all excursion reporting reads directly from `temperature_readings` and daily summary snapshots (`view_food_safety_log_summary_*`).