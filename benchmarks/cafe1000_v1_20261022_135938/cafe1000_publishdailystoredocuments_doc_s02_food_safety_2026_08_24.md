# Store s02 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated unit monitoring logged in `temperature_readings` (threshold ≤ 40°F). |
| Hot Holding | Heated holding unit monitoring logged in `temperature_readings` (threshold ≥ 140°F). |
| Sanitation Check | Scheduled store-level hygiene audit recorded in `sanitation_checks`. |
| Temperature Excursion | Any reading violating cold or hot holding limits; flags `is_out_of_range = 1`. |

## Metrics and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`; evaluated for `store_id = 3` with `out_of_range_count = 1`.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`; evaluates against 384 total completed checks enterprise-wide (2026-08-01 to 2026-08-24).
- **Refrigeration Critical Upper Limit** = `temp_value` > 40.0°F on cold equipment.
- **Hot Holding Critical Lower Limit** = `temp_value` < 140.0°F on heating equipment.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation verification executed and signed off. 384 enterprise records. | Yes |
| `MISSED` | Scheduled checklist window expired without submission. | No |
| `PASS` | Temperature reading within designated holding boundaries. | Yes |
| `FAIL` | Out-of-range reading requiring immediate corrective action. | No |

## Reporting Caveats

- For Store s02 (`store_id = 3`), exactly 1 out-of-range temperature event is recorded out of 1,537 system-wide readings.
- `sanitation_checks` spans 2026-08-01 through 2026-08-24 with 384 total logged events across all stores.
- Food safety mart table `ops_mart_food_safety_daily` covers 140 store-day rows restricted to the 2026-08-12 to 2026-08-23 window.
- External validation records show 1 health inspection on 2026-08-10 producing 3 inspection findings on 2026-08-11.