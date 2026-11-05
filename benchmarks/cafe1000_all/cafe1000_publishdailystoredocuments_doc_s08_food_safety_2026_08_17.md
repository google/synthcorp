# Store s08 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration monitoring logged in `temperature_readings` targeting $\le$ 41.0°F. |
| Hot Holding | Warming unit monitoring logged in `temperature_readings` targeting $\ge$ 135.0°F. |
| Sanitation Check | Daily hygiene and chemical sanitation task recorded in `sanitation_checks`. |
| Out-of-Range | A reading in `temperature_readings` violating safe holding thresholds. |

## Bespoke Metric Formulas and Thresholds

- **Cold Excursion**: `temperature` > 41.0 from `temperature_readings` for refrigeration units.
- **Hot Excursion**: `temperature` < 135.0 from `temperature_readings` for hot holding equipment.
- **Sanitation Completion Rate**: COUNT(`check_id`) WHERE `status = 'COMPLETED'` $\div$ COUNT(`check_id`) from `sanitation_checks`.
- **Excursion Count**: COUNT(`reading_id`) WHERE `is_out_of_range = 1`; network totals record 1 excursion for `store_id = 3` and 1 excursion for `store_id = 4`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified. | Yes |
| `MISSED` | Scheduled sanitation interval lapsed without entry. | No |
| `IN_RANGE` | Equipment reading within safe temperature boundaries. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe limits; requires action. | No |

## Reporting Caveats

- Out-of-range temperature excursions are isolated to `store_id = 3` (count: 1) and `store_id = 4` (count: 1); Store s08 logged 0 excursions across 1,088 total system readings.
- Table `sanitation_checks` holds 272 records covering 2026-08-01 through 2026-08-17.
- Daily summary views for food safety logs (`view_food_safety_log_summary_*`) return 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- The single network health inspection occurred on 2026-08-10 at 10:00:00 with 3 follow-up items in `inspection_findings`.