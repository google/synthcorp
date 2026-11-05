# Food Safety Log Summary — Store Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitored to prevent perishable bacterial growth. |
| Hot Holding | Heated storage monitored to maintain safe holding temperatures. |
| Sanitation Check | Periodic hygiene inspection logged in `sanitation_checks` (224 total rows). |
| Excursion | A `temperature_readings` log entry that falls outside defined threshold limits. |

## Bespoke Metrics & Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` from `temperature_readings`; store 3 logs `out_of_range_count = 1`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'completed'` ÷ COUNT(`check_id`) from `sanitation_checks` across the 224 system records.
- **Refrigeration Safe Threshold** = `temperature` reading must be ≤ 41°F; hot holding `temperature` reading must be ≥ 135°F.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `completed` | Sanitation check or temperature audit logged successfully. | Yes |
| `out_of_range` | Reading breached upper or lower safety limit. | No |
| `pending` | Scheduled inspection awaiting store staff input. | No |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows; daily joins must use `LEFT JOIN` or `FULL OUTER JOIN` to avoid dropping date records.
- Across the chain between 2026-08-01 and 2026-08-14, exactly 896 `temperature_readings` and 224 `sanitation_checks` were logged.
- The 3 `inspection_findings` recorded on 2026-08-11 correspond to 1 health inspection on 2026-08-10 10:00:00 and do not appear in raw store log summary views.
- The reporting table `ops_mart_food_safety_daily` stores 26 rows covering exclusively the window 2026-08-12 through 2026-08-13.