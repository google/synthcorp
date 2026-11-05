# Store s01 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | One `temperature_readings` row tracking refrigeration or hot holding equipment units. |
| Sanitation Check | One `sanitation_checks` row logging routine store sanitation inspection completions. |
| Excursion | Equipment temperature reading violating target food safety holding ranges. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Frequency** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Network-wide total is 3 across 256 readings (`store_id` 3: 1, `store_id` 4: 1, `store_id` 7: 1; Store s01 / `store_id` 1: 0).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`); baseline covers 64 scheduled checks across 2026-08-01 to 2026-08-04.
- **Refrigeration Standard** = `temperature` reading ≤ 41.0°F for walk-in coolers and cold beverage units.
- **Hot Holding Standard** = `temperature` reading ≥ 135.0°F for food warming stations.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation tasks confirmed complete and signed off. | Yes |
| `IN_RANGE` | Equipment reading adheres to refrigeration or hot holding limits. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe food temperature bounds. | No |

## 4. Reporting Caveats

- `sanitation_checks` has 64 rows and `temperature_readings` has 256 rows recorded between 2026-08-01 and 2026-08-04 15:30:00.
- Daily food safety log summaries cover 2026-08-01 (2 rows), 2026-08-02 (1 row), 2026-08-03 (1 row), and 2026-08-04 (3 rows).
- Out-of-range deviations occurred strictly at stores 3, 4, and 7 (1 count each); Store s01 has zero out-of-range temperature logs.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range monitoring relies directly on `temperature_readings`.