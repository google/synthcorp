# Food Safety Log Summary: Refrigeration and Hot Holding

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment verified to maintain food contact temperatures ≤ 41°F. |
| Hot Holding | Heating units verified to maintain holding temperatures ≥ 135°F. |
| Excursion | Equipment temperature reading exceeding standard operating boundaries (`OUT_OF_RANGE`). |
| Sanitation Check | Periodic store hygiene checklist recorded in `sanitation_checks` (400 total rows). |

## Metrics and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range` = 1 in `temperature_readings` (1,601 total records between 2026-08-01 and 2026-08-25).
- **Cold Holding Tolerance** = Stored value `temperature_f` > 41.0°F flags an out-of-range cold excursion.
- **Hot Holding Tolerance** = Stored value `temperature_f` < 135.0°F flags an out-of-range heat excursion.
- **Sanitation Completion Rate** = COUNT(CASE WHEN `status` = 'COMPLETED' THEN 1 END) ÷ COUNT(`check_id`) evaluated against `sanitation_checks`.

## Status Encodings

| Stored Value | Meaning | Counts as Compliant |
| --- | --- | --- |
| `IN_RANGE` | Equipment reading within thermal specification limits. | Yes |
| `OUT_OF_RANGE` | Excursion detected; triggers immediate corrective inspection. | No |
| `COMPLETED` | Sanitation procedure executed and logged by store staff. | Yes |
| `MISSED` | Scheduled inspection window elapsed without verification. | No |

## Reporting Caveats

- Exactly three stores recorded out-of-range temperatures network-wide: `store_id` 1 (Store s01, count = 1), `store_id` 3 (count = 1), and `store_id` 6 (count = 1).
- `sanitation_checks` covers 400 total checks logged between 2026-08-01 and 2026-08-25.
- Daily summary views (`view_food_safety_log_summary_*`) return 0 rows for dates 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Network health inspection data comprises 1 record in `health_inspections` (2026-08-10 10:00:00) with 3 rows in `inspection_findings` (2026-08-11).