# Store Food Safety & Sanitation Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Holding | Cold storage temperature monitoring logged in `temperature_readings`. |
| Hot Holding | Heated display and warming unit monitoring logged in `temperature_readings`. |
| Sanitation Check | Routine hygiene verification task recorded in `sanitation_checks`. |
| Temperature Excursion | Any recorded temperature reading flagged outside safe operational bounds. |

## Monitoring Metrics & Thresholds

- **Out of Range Count** = `COUNT(*)` from `temperature_readings` where values exceed specified equipment safety bounds; across the chain, `store_id = 4` has 1 excursion and `store_id = 5` has 2 excursions, while Store s01 (`store_id = 1`) has 0.
- **Sanitation Log Volume** = `COUNT(*)` from `sanitation_checks`; across the operational window 2026-08-01 through 2026-08-09, exactly 144 completed checks are recorded.
- **Total Temperature Readings** = `COUNT(*)` from `temperature_readings`, totaling 576 logged records across all monitored units.
- **Cold Holding Safety Limit** = Temperatures must not exceed 41°F as recorded in `temperature_readings.temperature`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `PENDING` | Sanitation check scheduled but not yet completed. | No |
| `MISSED` | Sanitation check not executed within the designated shift. | No |

## Reporting Caveats

- On 2026-08-07, `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries rolling up daily food safety metrics must handle empty summary partitions.
- Out-of-range readings are isolated to `store_id = 4` (count: 1) and `store_id = 5` (count: 2); store s01 holds no logged excursions in the reporting window.
- The `health_inspections`, `inspection_findings`, and `temperature_excursions` tables contain 0 rows; all audit queries must rely strictly on `temperature_readings` and `sanitation_checks`.