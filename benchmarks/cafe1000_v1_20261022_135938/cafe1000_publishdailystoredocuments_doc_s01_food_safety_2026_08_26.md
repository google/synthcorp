# Store s01 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Monitoring entry in `temperature_readings` tracking refrigeration and hot holding equipment. |
| Sanitation Check | Routine maintenance and hygiene verification recorded in `sanitation_checks`. |
| Out of Range Reading | Temperature measurement in `temperature_readings` violating defined hot or cold holding limits. |
| Inspection Finding | Documented non-compliance item in `inspection_findings` resulting from a formal health inspection. |

## 2. Bespoke Metric Formulas and Thresholds

- **Total Logged Temperature Readings**: COUNT(`reading_id`) from `temperature_readings` (1,665 system-wide rows across 2026-08-01 to 2026-08-26).
- **Completed Sanitation Checks**: COUNT(`check_id`) from `sanitation_checks` (416 total completed checks between 2026-08-01 and 2026-08-26).
- **Health Inspection Findings Count**: COUNT(`finding_id`) from `inspection_findings` (3 total findings recorded on 2026-08-11 against 1 inspection in `health_inspections` on 2026-08-10 10:00:00).
- **Food Safety Daily Summary Volume**: COUNT(`summary_id`) from `ops_mart_food_safety_daily` (166 total rows across the network for dates 2026-08-12 through 2026-08-25).

## 3. Status and Entity Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `temperature_readings` | Unit holding temperature logs (1,665 rows). | Yes |
| `sanitation_checks` | Completed station sanitation routines (416 rows). | Yes |
| `ops_mart_food_safety_daily` | Aggregated daily compliance mart records (166 rows). | Yes |
| `inspection_findings` | Violations cited during health authority audits (3 rows). | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows in the active database; out-of-range holding events must be evaluated directly from `temperature_readings` or daily views.
- Daily snapshot views `view_food_safety_log_summary_YYYY_MM_DD` show zero entries on select dates (2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26).
- Mart table `ops_mart_food_safety_daily` only covers operating days from 2026-08-12 to 2026-08-25; prior dates require raw log aggregations.
- Store s01 health inspection records are restricted to the single inspection conducted on 2026-08-10 10:00:00 with findings logged on 2026-08-11.