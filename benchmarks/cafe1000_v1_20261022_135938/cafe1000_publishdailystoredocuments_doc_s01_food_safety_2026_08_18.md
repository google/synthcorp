# Store Food Safety Log Reference Note

Systemwide monitoring logs 1,152 `temperature_readings` and 288 `sanitation_checks` between 2026-08-01 and 2026-08-18. Store monitoring specifically records `store_id = 6` with `out_of_range_count = 1`.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration storage maintained at or below 41°F. |
| Hot Holding | Heated storage maintained at or above 135°F prior to service. |
| Sanitation Check | Scheduled checklist verification recorded in `sanitation_checks` (288 rows). |
| Excursion Event | Any logged reading where monitored temperature falls outside safe holding limits. |

## Monitoring Formulas & Thresholds

- **Cold Holding Excursion**: `temperature_f > 41.0` evaluates column `temperature_f` in `temperature_readings`. Triggers corrective action flag if sustained.
- **Hot Holding Excursion**: `temperature_f < 135.0` evaluates column `temperature_f` in `temperature_readings`.
- **Out of Range Count**: SUM(`is_out_of_range`) from `temperature_readings`; flagged `out_of_range_count = 1` for `store_id = 6`.
- **Sanitation Check Compliance**: COUNT(`check_id`) WHERE `is_completed = true` ÷ planned checks; evaluates `sanitation_checks` (288 total rows logged across 2026-08-01 to 2026-08-18).

## Check Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Reading within safe threshold bounds. | Yes |
| `FAIL` | Out-of-range temperature requiring immediate remediation. | No |
| `COMPLETED` | Fully executed sanitation checklist in `sanitation_checks`. | Yes |
| `MISSED` | Unperformed or bypassed scheduled sanitation round. | No |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`, and `view_food_safety_log_summary_2026_08_15` returned 0 rows due to missing daily rollups.
- `ops_mart_food_safety_daily` contains 74 rows covering only 2026-08-12 through 2026-08-17; queries for earlier August dates must query base tables.
- One external health inspection occurred on 2026-08-10 at 10:00:00 with 3 logged findings on 2026-08-11; do not join findings to daily store temp logs without filtering by inspection date.