# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Unit log in `temperature_readings` monitoring cold refrigeration or hot holding equipment. |
| Sanitation Check | Task entry in `sanitation_checks` tracking completed store sanitation protocols. |
| Out-of-Range Reading | An observed equipment temperature falling outside standard safe threshold limits. |

## Metrics

- **Out-of-range temperature count** = COUNT(`reading_id`) WHERE `store_id = 3` AND `is_out_of_range = TRUE`; evaluates to 1 out-of-range reading.
- **Sanitation check volume** = COUNT(`check_id`) in `sanitation_checks`; evaluates to 224 completed checks between 2026-08-01 and 2026-08-14.
- **Total temperature logs** = COUNT(`reading_id`) in `temperature_readings`; evaluates to 896 total logged observations.

## Status encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged | Yes |
| `IN_RANGE` | Equipment reading within safe holding temperature parameters | Yes |
| `OUT_OF_RANGE` | Temperature excursion beyond threshold limits | No |

## Reporting caveats

- Filter explicitly for `store_id = 3` to isolate the single out-of-range reading (`out_of_range_count = 1`).
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows; breach events remain in `temperature_readings`.
- Summary view logs are empty for specific dates: `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows.
- The 1 recorded health inspection on 2026-08-10 10:00:00 corresponds to 3 rows in `inspection_findings` dated 2026-08-11.