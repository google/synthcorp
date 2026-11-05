# Store s04 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation logging across store locations through 2026-08-02 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Point-in-time check recorded in `temperature_readings` (128 total rows across chain). |
| Sanitation Check | Task logged in `sanitation_checks` (32 total rows, 2026-08-01 to 2026-08-02). |
| Out of Range | Reading outside safe thresholds; store_id 5 logged `out_of_range_count = 1`. |
| Food Safety Summary | Daily aggregate views `view_food_safety_log_summary_2026_08_01` and `_08_02`. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Threshold** = `temperature_readings.temp_value` ≤ 40.0°F for refrigeration equipment; readings above breach safety limits.
- **Hot Holding Threshold** = `temperature_readings.temp_value` ≥ 140.0°F for hot holding units in `equipment`.
- **Out of Range Count** = COUNT(`reading_id`) WHERE `temp_value` outside equipment operating range; store_id 5 equals 1.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ total checks in `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified | Yes |
| `NORMAL` | Temperature within acceptable holding bounds | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding limits | No |
| `PENDING` | Scheduled check not yet signed off | No |

## 4. Reporting Caveats

- Store_id 5 recorded 1 out-of-range temperature reading, but formal escalation tables `temperature_excursions` and `corrective_actions` contain 0 rows.
- Holding logs are restricted to 128 `temperature_readings` and 32 `sanitation_checks` between 2026-08-01 and 2026-08-02.
- Precomputed food safety log views contain 2 rows for `view_food_safety_log_summary_2026_08_01` and 1 row for `view_food_safety_log_summary_2026_08_02`.
- `grinder_calibrations` (32 rows) tracks espresso equipment settings and must not be queried for refrigeration or sanitation compliance.