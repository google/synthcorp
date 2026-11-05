# Store Food Safety Log Summary — Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold holding | Temperature monitoring of refrigeration equipment in `temperature_readings`. |
| Hot holding | Temperature monitoring of heated equipment in `temperature_readings`. |
| Sanitation check | Routine hygiene and cleaning task recorded in `sanitation_checks`. |
| Excursion | Logged temperature value falling outside prescribed safe operational limits. |

## 2. Bespoke Metrics & Thresholds

- **Out of range count** = `COUNT(*)` in `temperature_readings` where temperature breaches safe holding bands; logged at `store_id = 3` with `out_of_range_count = 1`.
- **Completed sanitation checks** = `COUNT(*)` in `sanitation_checks` (224 total rows recorded across the chain from 2026-08-01 to 2026-08-14).
- **Cold holding ceiling** = Value in `temperature_readings.temperature` > 41°F marks refrigeration out of range.
- **Hot holding floor** = Value in `temperature_readings.temperature` < 135°F marks hot holding out of range.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation task within safe limits. | Yes |
| `FAIL` | Out of range temperature or incomplete sanitation check. | No |
| `COMPLETE` | Logged verification in `sanitation_checks` confirmed by staff. | Yes |

## 4. Reporting Caveats

- Total food safety records comprise 896 rows in `temperature_readings` and 224 rows in `sanitation_checks` between 2026-08-01 and 2026-08-14.
- `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows.
- Store 3 logged an excursion event (`{'store_id': 3, 'out_of_range_count': 1}`) that must be isolated from standard Store s01 aggregations.
- Health inspection data tracks 1 record in `health_inspections` (2026-08-10 10:00:00) and 3 rows in `inspection_findings` (2026-08-11).