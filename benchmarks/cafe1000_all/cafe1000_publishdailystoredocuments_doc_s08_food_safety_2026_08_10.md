# Store s08 Food Safety Log Summary

Operational reference for refrigeration, hot holding monitoring, and completed sanitation checks across stores through 2026-08-10 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range Excursion | A `temperature_readings` record falling outside safe holding limits (refrigeration > 40°F or hot holding < 140°F). |
| Sanitation Check | A completed inspection entry in `sanitation_checks` validating store-level hygiene protocols. |
| Operational Window | Period active in food safety monitoring logs, covering 2026-08-01 through 2026-08-10. |

## Bespoke Formulas and Thresholds

- **Total Logged Temperature Readings**: `COUNT(*)` from `temperature_readings` (640 total system rows).
- **Store Out-of-Range Incidents**: `SUM(CASE WHEN reading_out_of_range = TRUE THEN 1 ELSE 0 END)` from `temperature_readings`. Exactly 4 stores recorded out-of-range events: Store 2 (1), Store 5 (1), Store 6 (1), and Store 8 (1).
- **Completed Sanitation Audit Volume**: `COUNT(*)` from `sanitation_checks` (160 total completed checks).
- **Health Inspection Findings Count**: `COUNT(*)` from `inspection_findings` (3 findings recorded across 1 inspection in `health_inspections` on 2026-08-10 10:00:00).

## Out-of-Range Temperature Distribution

| Store ID | Out of Range Count | Excursion Severity | Counts Toward Escalation |
| --- | --- | --- | --- |
| `2` | 1 | Single Excursion | Yes |
| `5` | 1 | Single Excursion | Yes |
| `6` | 1 | Single Excursion | Yes |
| `8` | 1 | Single Excursion | Yes |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_10` aggregates 4 records across stores, whereas `view_food_safety_log_summary_2026_08_07` contains 0 rows.
- Table `temperature_excursions` contains 0 rows; queries tracking excursions must evaluate raw records in `temperature_readings` directly.
- The `corrective_actions` table contains 0 rows; corrective measures following the 4 out-of-range readings are not captured in dedicated action logs.
- For Store 8 (`pos_s08`), food safety monitoring pairs with 18 POS Z-reports across the window; unclosed sessions do not block daily sanitation check ingestion.