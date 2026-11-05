# Store s07 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring for dairy and food units maintaining $\le$ 41°F. |
| Hot Holding | Temperature logging for warming equipment maintaining $\ge$ 135°F. |
| Excursion | An out-of-range temperature reading logged in `temperature_readings`. |
| Sanitation Check | Daily verified hygiene procedure recorded in `sanitation_checks`. |

## Bespoke Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `temp_value` violates holding limits. Target is 0; actual violations are `store_id = 7` with 1 out-of-range event and `store_id = 8` with 1 out-of-range event across 1,729 total rows.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`. Across the network, 432 checks were logged between 2026-08-01 and 2026-08-27.
- **Daily Safety Compliance** = Evaluated in `ops_mart_food_safety_daily` (178 rows, 2026-08-12 to 2026-08-26); flags non-compliant if out-of-range count $\ge$ 1.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed, logged, and verified. | Yes |
| `IN_RANGE` | Temperature reading within operational food safety boundaries. | Yes |
| `OUT_OF_RANGE` | Holding unit exceeded critical limit (1 reading at Store 7, 1 reading at Store 8). | No |
| `MISSED` | Required log window passed without a recorded reading. | No |

## Reporting Caveats

- Out-of-range excursions are strictly limited to `store_id: 7` (`out_of_range_count: 1`) and `store_id: 8` (`out_of_range_count: 1`); all other stores logged zero excursions.
- Daily aggregate views `view_food_safety_log_summary_*` contain 0 rows on specific dates (2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26).
- `ops_mart_food_safety_daily` spans only 2026-08-12 through 2026-08-26 (178 records); queries prior to 2026-08-12 must read raw `temperature_readings` directly.
- The 432 entries in `sanitation_checks` cover network operations from 2026-08-01 through 2026-08-27 15:30:00 without backfilled historical audit logs.