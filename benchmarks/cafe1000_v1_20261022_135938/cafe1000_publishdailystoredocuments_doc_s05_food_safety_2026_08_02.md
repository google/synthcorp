# Store s05 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring for store s05 (`store_id = 5`). Across the operational window 2026-08-01 through 2026-08-02, network food safety tables record 128 total temperature readings and 32 sanitation checks.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading violating safe refrigeration or hot holding control limits. |
| Sanitation Check | Routine sanitation task logged in `sanitation_checks` covering designated store zones. |
| Excursion | Sustained temperature breach requiring logging in `temperature_excursions` (0 rows logged). |
| Corrective Action | Operational remediation linked to a breach via `corrective_actions` (0 rows logged). |

## 2. Metrics

- **Store Out-of-Range Count** = COUNT(*) from `temperature_readings` where `store_id = 5` and reading is out of range. Evaluates to 1 for store s05 (`out_of_range_count = 1`).
- **Completed Sanitation Rate** = COUNT(*) completed checks ÷ planned checks from `sanitation_checks`. Store network contains 32 total records between 2026-08-01 and 2026-08-02.
- **Incident Escalation Rate** = COUNT(*) from `incident_reports` (0 rows total in database state).

## 3. Status Encodings

| Stored value | Meaning | Counts toward food safety compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation or audit checklist task finished and signed off | Yes |
| `IN_RANGE` | Equipment temperature within safe holding limits | Yes |
| `OUT_OF_RANGE` | Temperature deviation requiring immediate check (1 event for store 5) | No |
| `PENDING` | Scheduled inspection or task not yet executed | No |

## 4. Reporting Caveats

- For store s05 (`store_id = 5`), exactly 1 out-of-range temperature event is present in reporting views (`view_food_safety_log_summary_2026_08_01` has 2 rows, `view_food_safety_log_summary_2026_08_02` has 1 row).
- Both `temperature_excursions` and `corrective_actions` contain 0 rows across the network; temperature non-conformances did not trigger formal recorded excursion logs.
- `health_inspections` and `inspection_findings` remain at 0 rows; compliance tracking relies strictly on `sanitation_checks` (32 rows) and `temperature_readings` (128 rows).