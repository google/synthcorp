# Store s02 Food Safety Log Summary

Operational monitoring reference for store s02 covering refrigeration, hot holding, and sanitation logs across 1,473 `temperature_readings` and 368 `sanitation_checks` records.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration unit monitoring logged in `temperature_readings` (threshold ≤ 41.0°F). |
| Hot Holding | Heated holding cabinet and warming station monitoring logged in `temperature_readings` (threshold ≥ 135.0°F). |
| Excursion | A `temperature_readings` entry falling outside standard holding ranges; logs directly to `ops_mart_food_safety_daily`. |
| Sanitation Check | Scheduled hygiene and chemical concentration task tracked in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Cold Holding Excursion Count** = COUNT(`reading_id`) WHERE `unit_type = 'refrigeration'` AND `temp_reading > 41.0`. Threshold: 0 allowed per shift.
- **Hot Holding Excursion Count** = COUNT(`reading_id`) WHERE `unit_type = 'hot_holding'` AND `temp_reading < 135.0`. Threshold: 0 allowed per shift.
- **Sanitation Completion Rate** = COUNT(`check_id` WHERE `status = 'completed'`) ÷ COUNT(`check_id`). Threshold: 1.00 (100% daily completion across open shifts).
- **Corrective Action Gap** = COUNT(`reading_id` out of range) − COUNT(`corrective_actions`). Database contains 0 rows in `temperature_excursions` and `corrective_actions`.

## 3. Status Code and Check Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `completed` | Sanitation check performed and signed off within shift window. | Yes |
| `missed` | Scheduled sanitation interval lapsed without entry. | No |
| `in_range` | Temperature reading within critical control limits. | Yes |
| `out_of_range` | Reading exceeds limits; requires immediate logging and remediation. | No |

## 4. Reporting Caveats

- System operational tables show 0 rows in `temperature_excursions` and `corrective_actions`; unflagged out-of-range readings must be derived directly from raw `temperature_readings`.
- Specific snapshot dates (`2026-08-07`, `2026-08-13`, `2026-08-15`, `2026-08-20`, `2026-08-23`) show 0 rows in `view_food_safety_log_summary_*` due to uncommitted shift syncs.
- `health_inspections` recorded 1 audit on 2026-08-10 with 3 `inspection_findings` on 2026-08-11; do not merge health department findings with internal daily store logs.
- All timestamps evaluate in `America/Los_Angeles` up to simulation cutoff `2026-08-23 15:30:00`.