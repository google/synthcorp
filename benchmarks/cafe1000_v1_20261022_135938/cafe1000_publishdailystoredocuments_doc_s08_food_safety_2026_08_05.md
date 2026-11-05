# Store s08 Food Safety Log Summary & Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Equipment monitoring log in `temperature_readings` for refrigeration or hot holding. |
| Sanitation Check | Station hygiene verification record logged in `sanitation_checks`. |
| Out-of-Range Event | Temperature entry exceeding safe refrigeration or hot holding parameters. |

## Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) in `temperature_readings` where temperature violates limits; network total is 3 across 320 readings.
- **Sanitation Completion Count** = COUNT(`check_id`) in `sanitation_checks`; exactly 80 total checks logged from 2026-08-01 to 2026-08-05.
- **Refrigeration Threshold** = `temperature_readings.temperature` ≤ 41.0°F.
- **Hot Holding Threshold** = `temperature_readings.temperature` ≥ 135.0°F.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `MISSED` | Scheduled inspection omitted during daypart. | No |
| `IN_RANGE` | Equipment operates within temperature tolerance. | Yes |
| `OUT_OF_RANGE` | Temperature excursion recorded; requires corrective review. | No |

## Reporting Caveats

- Out-of-range counts across all 320 `temperature_readings` are limited to three stores: `store_id` 1 (1 count), `store_id` 2 (1 count), and `store_id` 8 (1 count).
- Total `sanitation_checks` row volume is exactly 80 entries across the operational window of 2026-08-01 to 2026-08-05.
- Daily summary row counts in `view_food_safety_log_summary_*` vary by date: 2026-08-01 (2 rows), 2026-08-02 (1 row), 2026-08-03 (1 row), 2026-08-04 (3 rows), and 2026-08-05 (3 rows).
- Operational data terminates at simulation timestamp 2026-08-05 15:30:00; evening holding and sanitation logs for 2026-08-05 are incomplete.