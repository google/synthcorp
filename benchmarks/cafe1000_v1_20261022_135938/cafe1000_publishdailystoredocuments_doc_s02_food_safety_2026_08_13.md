# Store s02 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Unit refrigeration monitoring recorded in `temperature_readings` (target threshold $\le$ 41°F). |
| Hot Holding | Heated product storage monitoring recorded in `temperature_readings` (target threshold $\ge$ 135°F). |
| Sanitation Check | Station cleanliness and chemical sanitization verification logged in `sanitation_checks`. |
| Out of Range | Temperature excursion violating standard operating thresholds for cold or hot equipment. |

## 2. Bespoke Metrics & Formulas

- **Refrigeration Compliance Rate** = COUNT(`reading_id`) WHERE `temperature_f` $\le$ 41.0 $\div$ COUNT(`reading_id`) across refrigeration units in `temperature_readings`.
- **Hot Holding Compliance Rate** = COUNT(`reading_id`) WHERE `temperature_f` $\ge$ 135.0 $\div$ COUNT(`reading_id`) across hot holding units in `temperature_readings`.
- **Out of Range Count** = COUNT(`reading_id`) WHERE (`equipment_type` = 'REFRIGERATION' AND `temperature_f` > 41.0) OR (`equipment_type` = 'HOT_HOLDING' AND `temperature_f` < 135.0).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status` = 'COMPLETED' $\div$ COUNT(`check_id`) logged in `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Compliant |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation task meets target range. | Yes |
| `FAIL` | Temperature out of safe range or sanitation check deficient. | No |
| `COMPLETED` | Sanitation audit procedure executed and verified. | Yes |
| `MISSED` | Scheduled sanitation routine not logged during shift. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; out-of-range events must be evaluated directly from `temperature_readings` (832 total system rows) or daily summary views (`view_food_safety_log_summary_*`).
- Log coverage spans 2026-08-01 through 2026-08-13 15:30:00; `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows.
- Network-wide sanitation verification totals 208 records in `sanitation_checks` and feeds 13 summary rows in `ops_mart_food_safety_daily`.
- Store s02 external health inspection occurred on 2026-08-10 10:00:00 (1 row in `health_inspections`), resulting in 3 logged issues on 2026-08-11 in `inspection_findings`.