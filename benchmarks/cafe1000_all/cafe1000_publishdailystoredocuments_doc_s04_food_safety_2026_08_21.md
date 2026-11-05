# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Monitoring | Cold storage unit thermal verification logged in `temperature_readings`. |
| Hot Holding Monitoring | Heated holding equipment logging in `temperature_readings`. |
| Sanitation Check | Scheduled hygiene and sanitization execution tracked in `sanitation_checks`. |
| Out-of-Range Reading | Temperature measurement breaching required cold or hot operational thresholds. |

## Bespoke Metrics

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`; evaluates against 1,345 rows in `temperature_readings`, yielding 0 for Store s04, 1 for `store_id` 3, and 1 for `store_id` 8.
- **Sanitation Check Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`; evaluates 336 rows in `sanitation_checks` between 2026-08-01 and 2026-08-21.
- **Inspection Finding Count** = COUNT(`finding_id`) logged against `health_inspections` (3 findings recorded on 2026-08-11 for 1 inspection on 2026-08-10).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation check meets food safety criteria. | Yes |
| `OUT_OF_RANGE` | Temperature reading outside safe parameters; occurs in `store_id` 3 and 8. | No |
| `COMPLETED` | Sanitation audit finished and recorded; 336 records total. | Yes |

## Reporting Caveats

- Store s04 logged 0 out-of-range temperature readings; out-of-range logs are isolated to `store_id` 3 (1 reading) and `store_id` 8 (1 reading).
- `temperature_excursions` and `corrective_actions` contain 0 rows, requiring analysts to query `temperature_readings` directly for excursion flags.
- `sanitation_checks` covers the operational window 2026-08-01 through 2026-08-21 across 336 entries with no unmonitored calendar gaps.
- Daily view partitions `view_food_safety_log_summary_*` contain 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.