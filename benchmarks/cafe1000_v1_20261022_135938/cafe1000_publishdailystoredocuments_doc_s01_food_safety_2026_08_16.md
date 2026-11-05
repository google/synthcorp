# Food Safety Log Summary — Temperature & Sanitation Monitoring

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | Any log in `temperature_readings` where temperature falls outside safe refrigeration or hot-holding limits. |
| Sanitation Check | Routine cleanliness and chemical log recorded in `sanitation_checks` per shift. |
| Daily Safety Summary | Aggregated compliance record stored in `ops_mart_food_safety_daily` across monitored locations. |

## Bespoke Metrics & Thresholds

- **Temperature Excursion Count** = `COUNT(reading_id)` WHERE `is_out_of_range = 1` (or equivalent threshold violation in `temperature_readings`). Bound strictly to zero tolerance; `store_id = 7` recorded `out_of_range_count = 1`.
- **Sanitation Execution Rate** = `COUNT(check_id)` in `sanitation_checks` evaluated against store schedule; network total is 256 completed checks between 2026-08-01 and 2026-08-16.
- **Aggregated Compliance Density** = `COUNT(*)` from `ops_mart_food_safety_daily`; exactly 51 rows across active dates.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `IN_RANGE` | Holding temperature strictly within mandated bounds. | Yes |
| `OUT_OF_RANGE` | Holding temperature breach (1 incident logged for `store_id = 7`). | Yes |
| `COMPLETED` | Sanitation tasks executed and verified by shift lead. | Yes |

## Reporting Caveats

- Total enterprise logs comprise 1,024 rows in `temperature_readings` and 256 rows in `sanitation_checks` between 2026-08-01 and 2026-08-16.
- In `temperature_readings`, exactly one breach is recorded across the network: `store_id = 7` with `out_of_range_count = 1`.
- Summary view `view_food_safety_log_summary_*` contains 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15; queries joining daily views must use outer joins to preserve date spines.
- Table `ops_mart_food_safety_daily` is populated only for dates 2026-08-12 through 2026-08-15 (51 rows total).