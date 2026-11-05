# Store s02 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Reading exceeding cold hold maximum (>41°F) or falling below hot hold minimum (<135°F) in `temperature_readings`. |
| Sanitation Check | Task record in `sanitation_checks` auditing surface hygiene and chemical PPM concentration. |
| Refrigeration Unit | Cold storage unit tracked in `equipment` and mapped to `storage_locations`. |
| Hot Holding Unit | Warming equipment tracked in `equipment` maintaining ready-to-serve product temperature. |

## 2. Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true` (or outside safe bounds); reads `store_id`, `temperature`, and `equipment_id`. Evaluates to 1 for `store_id = 5`.
- **Refrigeration Threshold** = `temperature` ≤ 41.0°F logged from cold storage equipment.
- **Hot Holding Threshold** = `temperature` ≥ 135.0°F logged from warming equipment.
- **Sanitation Completion Count** = COUNT(`check_id`) WHERE `status = 'completed'` in `sanitation_checks`; system records 32 checks across 2026-08-01 through 2026-08-02.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `completed` | Sanitation inspection verified and signed off. | Yes |
| `passed` | Temperature reading within mandatory critical limits. | Yes |
| `out_of_range` | Temperature reading breached target threshold; 1 event recorded for `store_id = 5`. | No |
| `pending` | Scheduled sanitation routine awaiting execution. | No |

## 4. Reporting Caveats

- Store s02 (`store_id = 5`) accounts for exactly 1 out-of-range temperature reading out of 128 network logs.
- Formal escalation table `temperature_excursions` contains 0 rows; transient non-compliant logs are captured directly in `temperature_readings`.
- Summary aggregation views contain 2 rows for `view_food_safety_log_summary_2026_08_01` and 1 row for `view_food_safety_log_summary_2026_08_02`.
- All operational logs reflect activity between 2026-08-01 and 2026-08-02 15:30:00.