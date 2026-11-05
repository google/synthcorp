# Store s04 Food Safety Log Summary

Food safety monitoring covers 576 total `temperature_readings` and 144 `sanitation_checks` recorded between 2026-08-01 and 2026-08-09.

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A `temperature_readings` record exceeding cold holding or falling below hot holding safety limits. |
| Sanitation Check | An execution log entry in `sanitation_checks` verifying unit sanitation completion. |
| Log Summary View | Daily food safety aggregation tables named `view_food_safety_log_summary_YYYY_MM_DD`. |

## Metric Formulas and Thresholds

- **Out-of-Range Log Count** = COUNT(`temperature_readings`) where temperature breaches threshold limits. Total is 1 for `store_id = 4` and 2 for `store_id = 5`.
- **Sanitation Check Total** = COUNT(`sanitation_checks.id`) completed across all stores (144 total logged).
- **Cold Holding Threshold** = Temperature readings must not exceed 41°F.
- **Hot Holding Threshold** = Temperature readings must remain at or above 135°F.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `IN_RANGE` | Monitored holding temperature is compliant. | Yes |
| `OUT_OF_RANGE` | Temperature breached safe holding limit (1 reading at store 4, 2 at store 5). | No |
| `COMPLETED` | Scheduled sanitation checklist task successfully performed. | Yes |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` contains 0 rows; logs for 2026-08-07 must be queried directly from `temperature_readings` and `sanitation_checks`.
- Store 4 (`store_id = 4`) has 1 out-of-range temperature record; Store 5 (`store_id = 5`) has 2 out-of-range records.
- The reporting window strictly encompasses entries from 2026-08-01 through 2026-08-09 15:30:00.