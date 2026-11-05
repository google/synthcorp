# Store s01 Food Safety Log Summary

Food safety monitoring reference for Store s01 and network peer locations covering refrigeration, hot holding, and sanitation logs across 2026-08-01 to 2026-08-10.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Monitored log in `temperature_readings` tracking refrigeration and hot holding units across 120 `equipment` items. |
| Out of Range | Temperature breach where cold holding exceeds 41°F or hot holding drops below 135°F. |
| Sanitation Check | Shift inspection logged in `sanitation_checks` tracking facility sanitation protocol execution (160 rows logged). |

## 2. Bespoke Metrics & Thresholds

- **Temperature Excursion Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Store s01 recorded 0 excursions; peer stores recorded 1 each at `store_id` 2, 5, 6, and 8.
- **Sanitation Completion Rate** = COUNT(`check_id` WHERE `status = 'COMPLETED'`) / COUNT(`check_id`), tracking full sanitation delivery across 160 total scheduled records.
- **Equipment Monitoring Density** = COUNT(`reading_id`) / COUNT(DISTINCT `equipment_id`), distributing 640 total readings across active monitored fixtures.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and fully validated | Yes |
| `IN_PROGRESS` | Check currently open during active shift | No |
| `MISSED` | Required sanitation check was skipped | No |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits | No |

## 4. Reporting Caveats

- Store s01 logged zero out-of-range temperature readings; out-of-range counts are strictly confined to `store_id` 2 (1), `store_id` 5 (1), `store_id` 6 (1), and `store_id` 8 (1).
- The network contains exactly 640 `temperature_readings` and 160 `sanitation_checks` between 2026-08-01 and 2026-08-10.
- Daily food safety view rows vary by date: `view_food_safety_log_summary_2026_08_07` has 0 rows, while 2026-08-10 contains 4 rows.
- Exactly 1 health inspection occurred across the network (2026-08-10 10:00:00) with 3 inspection findings.