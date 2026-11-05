# Store s03 Food Safety Log Summary

Operational monitoring reference for store s03 refrigeration, hot holding, and sanitation logs across the operational window 2026-08-01 to 2026-08-13.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Unit | Cold holding storage tracked via equipment sensors in `temperature_readings`. |
| Hot Holding | Heated display or storage unit monitored above critical food safety thresholds. |
| Sanitation Check | Scheduled station hygiene evaluation recorded in `sanitation_checks` (208 network rows). |
| Excursion | Out-of-range temperature event; 0 rows exist in `temperature_excursions`. |

## 2. Bespoke Metrics and Thresholds

- **Refrigeration Out-of-Range Rate** = COUNT(CASE WHEN `temperature` > 41.0 THEN 1 END) ÷ COUNT(`reading_id`) from `temperature_readings`. Threshold is 0.00.
- **Hot Holding Out-of-Range Rate** = COUNT(CASE WHEN `temperature` < 135.0 THEN 1 END) ÷ COUNT(`reading_id`) from `temperature_readings`. Threshold is 0.00.
- **Sanitation Completion Count** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` from `sanitation_checks`. Target is 100% of scheduled tasks.
- **Daily Safety Variance Volume** = COUNT(*) from `view_food_safety_log_summary_YYYY_MM_DD`. Ranging from 0 to 4 daily summary records.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and finalized on shift. | Yes |
| `PASS` | Temperature reading falls inside operational boundary. | Yes |
| `FAIL` | Temperature out of range or incomplete checklist. | No |
| `CORRECTED` | Remediation performed immediately upon discovery. | Yes |

## 4. Reporting Caveats

- `view_food_safety_log_summary` contains 0 rows on 2026-08-07 and 2026-08-13; queries spanning these dates must handle null view outputs.
- Table `temperature_readings` contains 832 chain-wide records (2026-08-01 to 2026-08-13), while `temperature_excursions` and `corrective_actions` contain 0 rows.
- Network-wide inspection activity records 1 health inspection on 2026-08-10 10:00:00 producing 3 records in `inspection_findings` on 2026-08-11.
- Sanitation checks log strictly positive completions (208 total records); unperformed tasks are omitted rather than recorded as null rows.