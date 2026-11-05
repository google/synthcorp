# Store Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Log entry in `temperature_readings` for refrigeration and hot holding units. |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks`. |
| Out-of-Range Excursion | Reading where recorded temperature falls outside safe operational thresholds. |

## Bespoke Metrics & Thresholds

- **Excursion Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true` in `temperature_readings`. Store 2 logged 1 excursion; store 6 logged 1 excursion; store s04 logged 0 excursions out of 1,793 total network readings.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'completed'` in `sanitation_checks`. Exactly 448 checks were completed across the chain between 2026-08-01 and 2026-08-28.
- **Excursion Action Threshold** = Any record where `out_of_range_count >= 1` flags mandatory corrective action.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `completed` | Sanitation check finished and validated across 448 operational check records. | Yes |
| `in_range` | Temperature reading within operational cold or hot holding bounds. | Yes |
| `out_of_range` | Unit temperature violation; recorded 1 time for store 2 and 1 time for store 6. | No |

## Reporting Caveats

- Out-of-range temperature logs across the entire estate are restricted to store 2 (1 count) and store 6 (1 count); store s04 maintained full temperature compliance.
- Table `ops_mart_food_safety_daily` covers 189 rows strictly between 2026-08-12 and 2026-08-27, whereas raw `sanitation_checks` spans 2026-08-01 through 2026-08-28.
- One formal inspection is recorded in `health_inspections` on 2026-08-10 10:00:00 with 3 findings logged in `inspection_findings` on 2026-08-11.
- Daily snapshot views `view_food_safety_log_summary_YYYY_MM_DD` report 0 to 4 records per calendar day and omit non-reporting dates.