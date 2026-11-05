# Store s02 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Out of Range Reading | Any `temperature_readings` record breaching safe limits; store_id 2 logged 1, store_id 4 logged 1. |
| Sanitation Check | Standard sanitation inspection logged in `sanitation_checks` (352 total rows between 2026-08-01 and 2026-08-22). |
| Temperature Excursion | Escalated deviation recorded in `temperature_excursions` (0 rows logged). |
| Corrective Action | Formal remediation documented in `corrective_actions` (0 rows logged). |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`; alert threshold is > 0; across 1,409 `temperature_readings`, store_id 2 has 1 and store_id 4 has 1.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`sanitation_checks.check_id`); operational target is 1.00.
- **Health Inspection Findings** = COUNT(`inspection_findings.finding_id`) WHERE `inspection_id = health_inspections.inspection_id`; 3 findings logged on 2026-08-11 from 1 inspection on 2026-08-10.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and signed off. | Yes |
| `PASS` | Temperature reading within safe holding limits. | Yes |
| `FAIL` | Reading breached refrigeration/hot-holding band (1 at store_id 2, 1 at store_id 4). | No |
| `PENDING` | Scheduled inspection awaiting execution. | No |

## 4. Reporting Caveats

- System contains 1,409 `temperature_readings` and 352 `sanitation_checks` spanning 2026-08-01 to 2026-08-22.
- Both `temperature_excursions` and `corrective_actions` contain 0 rows, confirming out-of-range events were cleared without opening formal excursion workflows.
- `view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`, `view_food_safety_log_summary_2026_08_15`, and `view_food_safety_log_summary_2026_08_20` contain 0 rows.
- Store s02 maps directly to `store_id = 2` in core warehouse models.