# Store s02 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-03 through simulation timestamp 2026-08-03 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous chilled storage logged in `temperature_readings`. |
| Hot Holding | Heated display storage logged in `temperature_readings`. |
| Out of Range | Reading exceeding critical control limits; store 8 logged `out_of_range_count = 1`. |
| Sanitation Check | Periodic store hygiene audits captured in `sanitation_checks` (48 total rows). |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Temperature Threshold**: `reading_value` ≤ 41.0°F for cold holding units from `temperature_readings.temperature`.
- **Hot Holding Temperature Threshold**: `reading_value` ≥ 135.0°F for hot food holding units from `temperature_readings.temperature`.
- **Out of Range Count**: SUM(`is_out_of_range`) from `temperature_readings` where `store_id = 8`; evaluates to 1.
- **Sanitation Completion Rate**: COUNT(`check_id`) from `sanitation_checks` where `status = 'COMPLETED'` divided by scheduled checks.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified. | Yes |
| `MISSED` | Scheduled sanitation window lapsed without entry. | No |
| `IN_SPEC` | Holding temperature within safe thermal parameters. | Yes |
| `OUT_OF_RANGE` | Excursion flagged; triggers corrective action. | No |

## 4. Reporting Caveats

- `temperature_readings` contains 192 network rows; `store_id = 8` represents exactly 1 out-of-range incident.
- `sanitation_checks` has 48 rows systemwide between 2026-08-01 and 2026-08-03.
- Daily aggregation views contain 2 rows in `view_food_safety_log_summary_2026_08_01`, 1 row in `view_food_safety_log_summary_2026_08_02`, and 1 row in `view_food_safety_log_summary_2026_08_03`.
- Readings cut off at 2026-08-03 15:30:00; evening shifts are not populated for the final day.