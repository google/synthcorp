# Food Safety Log Summary & Monitoring Guide

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature tracking for refrigeration units; target <= 41°F. |
| Hot Holding | Temperature tracking for heated display and warming units; target >= 135°F. |
| Temperature Excursion | Reading logged outside acceptable critical safety limits. |
| Sanitation Check | Facility hygiene verification logged in `sanitation_checks`. |

## Metrics & Thresholds

- **Out-of-Range Count** = `COUNT(*)` from `temperature_readings` where temperature deviates from target bands. Across 1,793 readings, store 2 has 1 out of range, and store 6 has 1 out of range.
- **Sanitation Check Completion** = `COUNT(*)` in `sanitation_checks`; exactly 448 checks completed across the estate between 2026-08-01 and 2026-08-28.
- **Critical Excursion Ratio** = Out-of-range readings ÷ total `temperature_readings` (2 ÷ 1,793, or 0.11%).
- **Audit Defect Count** = `COUNT(*)` in `inspection_findings`; exactly 3 findings tied to the single health inspection on 2026-08-10.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Holding temperature within safe HACCP operating limits | Yes |
| `OUT_OF_RANGE` | Unit temperature outside safe holding window | No |
| `COMPLETED` | Sanitation routine verified and signed off | Yes |
| `INCOMPLETE` | Sanitation routine missed or unverified | No |

## Reporting Caveats

- Table `temperature_excursions` contains 0 rows; query `temperature_readings` directly to identify excursions rather than joining dedicated excursion tables.
- A single health inspection exists in `health_inspections` (logged 2026-08-10 10:00:00), which generated 3 records in `inspection_findings` on 2026-08-11.
- Out-of-range temperature records are isolated to store 2 (`out_of_range_count = 1`) and store 6 (`out_of_range_count = 1`).
- Daily safety summaries are aggregated in `ops_mart_food_safety_daily` (189 rows), spanning 2026-08-12 to 2026-08-27.