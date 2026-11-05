# Store s03 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment monitoring logged in `temperature_readings` (640 total rows). |
| Hot Holding | Heated storage monitoring ensuring items remain above safety thresholds. |
| Sanitation Check | Scheduled store hygiene checklist recorded in `sanitation_checks` (160 total rows). |
| Out of Range | Temperature excursion violating safe equipment operating thresholds. |

## 2. Metric Formulas & Thresholds

- **Refrigeration Safe Zone**: `reading_value` <= 41.0°F in `temperature_readings`; excursions trigger out-of-range flags.
- **Hot Holding Safe Zone**: `reading_value` >= 135.0°F in `temperature_readings`; readings below 135.0°F trigger out-of-range flags.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks` WHERE `status = 'COMPLETED'`) ÷ COUNT(`sanitation_checks`).
- **Store Excursion Count**: SUM(`out_of_range_count`) per store; store 2 = 1, store 5 = 1, store 6 = 1, store 8 = 1, and store 3 (`s03`) = 0.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within defined safe threshold limits | Yes |
| `FAIL` | Reading breached threshold; excursion recorded | No |
| `COMPLETED` | Sanitation audit performed and signed off | Yes |
| `MISSED` | Scheduled sanitation routine not completed | No |

## 4. Reporting Caveats

- Store 3 (`s03`) had 0 out-of-range readings; recorded excursions across the network were restricted to store 2 (1), store 5 (1), store 6 (1), and store 8 (1).
- Operational food safety data covers the window 2026-08-01 to 2026-08-10 across 160 sanitation records and 640 temperature readings.
- Daily food safety rollup `view_food_safety_log_summary_2026_08_07` contains 0 rows; all other daily snapshots contain 1 to 4 rows.
- A single network health inspection occurred on 2026-08-10 10:00:00 producing 3 records in `inspection_findings`.