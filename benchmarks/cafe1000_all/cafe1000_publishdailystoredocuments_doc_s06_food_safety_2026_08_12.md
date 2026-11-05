# Store s06 Food Safety Log Reference

System-wide monitoring from 2026-08-01 to 2026-08-12 covers 768 `temperature_readings`, 192 `sanitation_checks`, and 1 `health_inspections` event.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Hot Holding | Continuous thermal monitoring logged in `temperature_readings` for heated food items. |
| Refrigeration Holding | Cold storage temperature monitoring logged in `temperature_readings`. |
| Sanitation Check | Scheduled facility sanitation verification recorded in `sanitation_checks`. |
| Out-of-Range Reading | Temperature log exceeding safety thresholds, triggering corrective action. |

## 2. Metric Formulas & Thresholds

- **Out-of-Range Frequency** = `COUNT(reading_id)` WHERE temperature is out of range. Chain excursion total is 4: Store 1 (1), Store 2 (1), Store 4 (1), and Store 7 (1). Store s06 has 0 out-of-range readings.
- **Completed Sanitation Check Total** = `COUNT(check_id)` in `sanitation_checks`; 192 total completed checks logged across the estate between 2026-08-01 and 2026-08-12.
- **Formal Inspection Finding Count** = `COUNT(finding_id)` in `inspection_findings`; 3 findings recorded on 2026-08-11 following the 2026-08-10 health inspection.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine performed and verified. | Yes |
| `PASS` | Temperature reading within legal holding tolerance. | Yes |
| `OUT_OF_RANGE` | Holding temperature outside safe threshold. | No |
| `PENDING` | Scheduled check not yet logged. | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; excursions are captured directly within `temperature_readings` and summarized daily in `view_food_safety_log_summary_*`.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows due to reporting lag; do not treat missing rows as zero readings.
- Store s06 maintained zero out-of-range holding readings across all 768 chain-wide checks.
- Health inspection findings (3 total) apply to the single audit on 2026-08-10 10:00:00 and do not alter historical daily sanitation counts.