# HACCP Food Safety Plan (`doc_cafe_haccp_food_safety_plan.md`)

As of 2026-08-01 04:00:00, food safety protocols cover 15 `equipment` units (commissioned 2026-05-03), 4 `storage_locations`, 40 `ingredients`, and 4 `permits_licenses` (dated 2026-06-02).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Critical Control Point (CCP) | Monitored refrigeration units in `equipment`: dairy walk-in coolers, under-counter reach-ins, and pastry display cases. |
| Temperature Excursion | Any `temperature_readings` entry for a walk-in or reach-in exceeding 41.0 F (`within_range = 0`). |
| Sanitation Check | Daily verification of food contact surfaces recorded in `sanitation_checks` by any of the 14 active `employees`. |
| Corrective Action Plan | Remediation steps logged in `inspection_findings` following `health_inspections`, or in `maintenance_work_orders` routed to the 4 `service_vendors`. |
| Spoilage Disposal | Out-of-spec items from the 40 `ingredients` or 16 `menu_items` discarded and logged in `waste_log`. |

## 2. Metrics & Thresholds

- **CCP Thermal Limit** = `temperature_readings` for dairy walk-in coolers and under-counter reach-ins must remain $\le$ 41.0 F. Readings > 41.0 F set `within_range = 0`.
- **CCP Compliance Rate** = `COUNT(*)` WHERE `within_range = 1` $\div$ `COUNT(*)` in `temperature_readings`.
- **Excursion Waste Rate** = `COUNT(*)` in `waste_log` attributed to thermal excursion $\div$ `COUNT(*)` in `temperature_readings` WHERE `within_range = 0`.
- **Finding Closure Rate** = Resolved rows in `inspection_findings` $\div$ total `inspection_findings` linked to `health_inspections`.

## 3. Encodings (`temperature_readings.within_range`)

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `1` | Temperature $\le$ 41.0 F for dairy walk-in coolers and under-counter reach-ins. | Yes |
| `0` | Temperature > 41.0 F; triggers corrective action and potential `waste_log` disposal. | No |

## 4. Reporting Caveats

- At 2026-08-01 04:00:00, operational logging tables (`temperature_readings`, `sanitation_checks`, `waste_log`, `health_inspections`, `inspection_findings`, `water_filter_changes`, and `maintenance_work_orders`) contain 0 rows; compliance queries must handle division by zero.
- All 15 `equipment` units share the commissioning date 2026-05-03; filter by CCP unit type when isolating dairy walk-in coolers, under-counter reach-ins, and pastry display cases.
- Although 4 `training_courses` and 14 `employees` (hired 2026-07-25) exist, `training_completions` has 0 rows; do not join on completed training to filter valid `sanitation_checks`.