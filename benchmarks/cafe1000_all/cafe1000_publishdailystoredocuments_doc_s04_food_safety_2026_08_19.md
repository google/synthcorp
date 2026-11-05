# Store s04 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation monitoring between 2026-08-01 and 2026-08-19 across 1,217 `temperature_readings` and 304 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage monitored in `temperature_readings` against a maximum threshold of 41.0°F. |
| Hot Holding | Heated holding stations monitored in `temperature_readings` against a minimum threshold of 135.0°F. |
| Sanitation Check | Surface hygiene inspection logged in `sanitation_checks` during shift operations. |
| Excursion | A `reading_temp` logging out of range; requires corrective action or unit disposal. |

## 2. Metric Formulas and Thresholds

- **Refrigeration Out-of-Range Count** = COUNT(`reading_id`) WHERE `unit_type = 'refrigeration'` AND `reading_temp > 41.0`. Across the estate, store 1 has 2 out of range readings, store 6 has 1, and store 4 has 0.
- **Hot Holding Compliance** = COUNT(`reading_id`) WHERE `unit_type = 'hot_holding'` AND `reading_temp >= 135.0` ÷ COUNT(`reading_id`).
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`. Total network sanitation checks equal 304 records from 2026-08-01 to 2026-08-19.
- **Corrective Waste Trigger** = An excursion lasting > 2 hours requires line disposal in `waste_log` (network total 68 entries).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and completed during designated shift. | Yes |
| `MISSED` | Scheduled check skipped during the operational shift window. | No |
| `IN_SPEC` | Reading falls strictly within operating temperature parameters. | Yes |
| `OUT_OF_RANGE` | Temperature breached safe holding boundaries (3 total across network). | No |

## 4. Reporting Caveats

- Out-of-range counts specifically isolate Store 1 (`out_of_range_count`: 2) and Store 6 (`out_of_range_count`: 1); Store 4 logged zero out-of-range readings.
- Aggregate view `view_food_safety_log_summary_*` contains 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15.
- Formal health audits log 1 event in `health_inspections` on 2026-08-10 with 3 records in `inspection_findings` on 2026-08-11.
- Daily food safety mart entries (`ops_mart_food_safety_daily`) cover 85 rows spanning 2026-08-12 to 2026-08-18 only.