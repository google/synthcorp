# Store s03 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A `temperature_readings` record exceeding refrigeration or hot holding critical control thresholds. |
| Sanitation Check | A verified hygiene or cleaning inspection logged in `sanitation_checks` (304 total rows). |
| Holding Log | Periodic temperature capture across cold refrigeration and hot holding equipment (1,217 total rows). |

## Metrics and Thresholds

- **Out-of-Range Incidents** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Store 1 logged 2 out-of-range readings; Store 6 logged 1; Store s03 logged 0.
- **Sanitation Check Completion** = COUNT(`check_id`) from `sanitation_checks` evaluated between 2026-08-01 and 2026-08-19 (304 completed records).
- **Inspection Finding Count** = COUNT(`finding_id`) from `inspection_findings` resulting from `health_inspections` (3 findings recorded on 2026-08-11).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `IN_RANGE` | Temperature reading within operational safety limits. | Yes |
| `OUT_OF_RANGE` | Reading breached safety tolerance (`store_id` 1: 2; `store_id` 6: 1). | No |
| `COMPLETED` | Fully executed sanitation checklist in `sanitation_checks`. | Yes |

## Reporting Caveats

- Store s03 logged 0 out-of-range temperature readings; out-of-range events across the chain are isolated to `store_id = 1` (2 events) and `store_id = 6` (1 event).
- `ops_mart_food_safety_daily` contains 85 aggregated rows covering only the window 2026-08-12 through 2026-08-18.
- Daily food safety log summary views return zero rows for 2026-08-07, 2026-08-13, and 2026-08-15 (`view_food_safety_log_summary_YYYY_MM_DD`).
- Exactly 1 health inspection exists across the chain, occurring on 2026-08-10 10:00:00 with 3 associated findings on 2026-08-11.