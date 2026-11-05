# Store s05 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-09 across retail network, covering refrigeration, hot holding monitoring, and completed sanitation logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | A record in `temperature_readings` exceeding cold hold max or below hot hold min thresholds. |
| Sanitation Check | A verified hygiene audit record logged in `sanitation_checks` (144 total system rows). |
| Temperature Excursion | An out-of-range event requiring corrective intervention; tracked in `temperature_excursions` (0 active rows). |
| Storage Location | Assigned refrigeration or holding unit logged in `storage_locations` (32 tracked locations). |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`temperature_readings.id`) WHERE `temp_value` outside safe threshold limits. Store 4 logs 1 excursion; Store 5 logs 2 excursions (`[{'store_id': 4, 'out_of_range_count': 1}, {'store_id': 5, 'out_of_range_count': 2}]`).
- **Refrigeration Holding Threshold** = `temp_value` must be ≤ 41.0°F for all cold holding equipment.
- **Hot Holding Threshold** = `temp_value` must be ≥ 135.0°F for heated storage.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.id`) completed per scheduled inspection cycle (144 total system checks executed).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation check within safe tolerance limits. | Yes |
| `OUT_OF_RANGE` | Temperature reading outside safe threshold; triggers alert flag. | No |
| `COMPLETED` | Sanitation check checklist finalized and logged by store staff. | Yes |
| `PENDING` | Check scheduled but verification signature not yet submitted. | No |

## 4. Reporting Caveats

- `temperature_readings` contains 576 rows total across the chain; Store s05 specifically generated 2 out-of-range records.
- Formal escalation logs in `temperature_excursions` and `corrective_actions` contain 0 rows; excursions were managed in-line.
- Summary reporting views (`view_food_safety_log_summary_2026_08_01` through `2026_08_09`) track between 0 and 3 daily exception records across stores.
- Sanitation checks completed span strictly between 2026-08-01 and 2026-08-09.