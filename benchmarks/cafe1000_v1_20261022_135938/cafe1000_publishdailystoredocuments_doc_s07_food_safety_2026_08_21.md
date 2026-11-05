# Store s07 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A record in `temperature_readings` where temperature breaches safe holding boundaries. |
| Sanitation Check | Periodic store cleanliness and protocol completion record logged in `sanitation_checks`. |
| Health Inspection Finding | A cited violation in `inspection_findings` linked to a formal `health_inspections` event. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) from `temperature_readings` where values fall outside refrigeration or hot holding boundaries. Recorded out-of-range events: `store_id = 3` (1 reading), `store_id = 8` (1 reading); Store s07 maintained 0 out-of-range events.
- **Sanitation Completion Total** = COUNT(`check_id`) from `sanitation_checks`. Network total across the operational period is 336 completed checks.
- **Inspection Finding Count** = COUNT(`finding_id`) in `inspection_findings` mapped to `health_inspections`. Exactly 3 findings exist across the network, tied to the 2026-08-10 inspection.

## 3. Status and Compliance Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Holding temperature or sanitation task met all safety standards | Yes |
| `EXCURSION` | Unit out of safe temperature range; requires corrective action | No |
| `COMPLETE` | Scheduled sanitation routine executed and signed off | Yes |
| `MISSED` | Mandatory sanitation interval elapsed without logged execution | No |

## 4. Reporting Caveats

- Store s07 has zero temperature excursions in the simulation window; network excursions are strictly limited to `store_id = 3` (1 count) and `store_id = 8` (1 count).
- The full operational log comprises 1,345 records in `temperature_readings` and 336 records in `sanitation_checks` spanning 2026-08-01 through 2026-08-21 15:30:00.
- Daily food safety reporting views (`view_food_safety_log_summary_*`) vary between 0 and 4 rows per partition date.
- Dedicated mart table `ops_mart_food_safety_daily` covers 107 rows starting from 2026-08-12 to 2026-08-20; earlier August dates require querying raw operational tables.