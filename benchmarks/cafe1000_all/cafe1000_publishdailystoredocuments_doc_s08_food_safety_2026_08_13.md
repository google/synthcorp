# Store s08 Food Safety Log Summary

Operational reference for store s08 (America/Los_Angeles) refrigeration, hot holding monitoring, and sanitation compliance across the 2026-08-01 to 2026-08-13 audit window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Refrigeration or hot holding monitoring entry in `temperature_readings` (832 rows total). |
| Sanitation Check | Routine cleanliness and hygiene completion record logged in `sanitation_checks` (208 rows total). |
| Food Safety Daily Summary | Daily monitoring view `view_food_safety_log_summary_YYYY_MM_DD` capturing out-of-range logs and completed checks (26 cumulative rows). |
| Inspection Finding | Deficiencies logged during regulatory audits in `inspection_findings` (3 rows dated 2026-08-11). |

## 2. Metric Formulas and Thresholds

- **Total Logged Checks** = COUNT(`sanitation_checks.check_id`); baseline of 208 completed checks across all stores between 2026-08-01 and 2026-08-13.
- **Excursion Incident Count** = COUNT(`temperature_excursions.excursion_id`); evaluates to 0 rows against 832 total readings in `temperature_readings`.
- **Corrective Action Volume** = COUNT(`corrective_actions.action_id`); evaluates to 0 rows.
- **Ops Food Safety Mart Records** = COUNT(`ops_mart_food_safety_daily.mart_id`); 13 daily records materialized through 2026-08-12.

## 3. Reporting Caveats

- `view_food_safety_log_summary` yields exactly 0 rows on 2026-08-07 and 2026-08-13; peak counts occurred on 2026-08-10 (4 rows) and 2026-08-12 (4 rows).
- Although `temperature_readings` holds 832 rows, `temperature_excursions` contains 0 rows and `corrective_actions` contains 0 rows.
- The network contains exactly 1 health inspection (`health_inspections` on 2026-08-10 10:00:00) associated with 3 records in `inspection_findings` on 2026-08-11.
- `ops_mart_food_safety_daily` covers 13 days through 2026-08-12; data for 2026-08-13 is pending processing as of simulation timestamp 2026-08-13 15:30:00.