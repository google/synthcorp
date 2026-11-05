# Store s07 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Chilled storage monitored in `temperature_readings` (safe band: 32°F–41°F). |
| Hot Holding | Heated display monitored in `temperature_readings` (safe band: ≥ 135°F). |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks`. |
| Excursion | Any `temperature_readings` log outside operational holding bands. |

## Metric Formulas and Thresholds

- **Cold holding excursion rate** = COUNT(`temp_reading` > 41 OR `temp_reading` < 32) ÷ COUNT(`temp_reading`) from `temperature_readings`.
- **Hot holding excursion rate** = COUNT(`temp_reading` < 135) ÷ COUNT(`temp_reading`) from `temperature_readings`.
- **Sanitation compliance rate** = COUNT(`status` = 'PASS') ÷ COUNT(`check_id`) from `sanitation_checks`.
- **Inspection finding resolution days** = `inspection_findings.resolved_at` − `health_inspections.inspected_at`.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature or sanitation checklist parameter met | Yes |
| `CORRECTED` | Immediate corrective action resolved excursion on site | Yes |
| `FAIL` | Sanitation verification or operational limit unmet | No |
| `OUT_OF_RANGE` | Equipment reading logged beyond mandatory safety thresholds | No |

## Reporting Caveats

- Systemwide tables track 1,281 rows in `temperature_readings` and 320 rows in `sanitation_checks` from 2026-08-01 through 2026-08-20.
- `view_food_safety_log_summary_*` contains 0 rows for dates 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20; do not treat zero rows as 100% compliance.
- Chain-level official inspections log 1 event in `health_inspections` (2026-08-10 10:00:00) with 3 findings recorded in `inspection_findings` on 2026-08-11.
- Production mart table `ops_mart_food_safety_daily` comprises 98 rows covering only 2026-08-12 through 2026-08-19; dates before 2026-08-12 must be queried from daily views.