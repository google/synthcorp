# Store s06 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration log | Periodic temperature monitoring for cold storage units in `temperature_readings`. |
| Hot holding log | Periodic temperature monitoring for warming units in `temperature_readings`. |
| Sanitation check | Facility hygiene and station sanitation inspection in `sanitation_checks`. |
| Out of range count | Tally of log entries breaching prescribed hot or cold temperature bounds. |

## Metrics and Thresholds

- **Out of range count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`; evaluates to 1 for `store_id = 5`.
- **Refrigeration safe threshold** = `temperature_f` ≤ 41.0°F from `temperature_readings` for refrigeration units.
- **Hot holding safe threshold** = `temperature_f` ≥ 135.0°F from `temperature_readings` for hot holding equipment.
- **Sanitation completion rate** = COUNT(`check_id`) WHERE `status = 'completed'` ÷ total scheduled rows in `sanitation_checks`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `completed` | Task or sanitation check executed and logged. | Yes |
| `flagged` | Out-of-range temperature recorded; operational warning. | No |
| `missed` | Scheduled window elapsed without recorded reading. | No |

## Reporting Caveats

- Log summaries are split across `view_food_safety_log_summary_2026_08_01` (2 rows) and `view_food_safety_log_summary_2026_08_02` (1 row).
- Across all 128 rows in `temperature_readings`, exactly one breach is recorded: `store_id: 5` with `out_of_range_count: 1`.
- The database contains 32 rows in `sanitation_checks` between 2026-08-01 and 2026-08-02; `temperature_excursions` and `corrective_actions` contain 0 rows.
- Store s06 POS activity processed 75 tickets ($696.74 gross revenue) across this period without automated registers lockouts from safety logs.