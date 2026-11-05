# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitoring logged in `temperature_readings`. |
| Hot Holding | Heated storage monitoring logged in `temperature_readings`. |
| Sanitation Check | Surface and station hygiene audits logged in `sanitation_checks`. |
| Out of Range | Temperature observation violating cold holding (≤ 41°F) or hot holding (≥ 135°F) safe limits. |

## Bespoke Metrics & Thresholds

- **Out of Range Incidents** = COUNT(`reading_id`) WHERE `is_out_of_range = true`; evaluates to 1 for `store_id = 3`, 1 for `store_id = 7`, and 1 for `store_id = 8` out of 384 total `temperature_readings`.
- **Sanitation Check Volume** = COUNT(`check_id`) from `sanitation_checks`; exactly 96 completed checks logged across the estate.
- **Excursion Escalation Rate** = COUNT(`excursion_id`) in `temperature_excursions` ÷ COUNT(`reading_id`) out of range; threshold is 1.0, current value is 0.0 (0 rows in `temperature_excursions`).

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Inspection or reading within acceptable operating variance. | Yes |
| `FAIL` | Out-of-range temperature or deficient sanitation check. | No |
| `RESOLVED` | Completed corrective remediation on equipment. | Yes |

## Reporting Caveats

- `temperature_excursions` has 0 rows and `corrective_actions` has 0 rows; out-of-range incidents for stores 3, 7, and 8 exist solely in `temperature_readings`.
- `sanitation_checks` covers 96 rows between 2026-08-01 and 2026-08-06 without associated health inspection records (`health_inspections` has 0 rows).
- Only stores 3, 7, and 8 have recorded out-of-range events (`out_of_range_count` = 1 each); all other stores logged 0 out-of-range readings.
- Daily aggregation views (`view_food_safety_log_summary_*`) vary from 1 row (2026-08-02, 2026-08-03), 2 rows (2026-08-01), to 3 rows (2026-08-04 through 2026-08-06).