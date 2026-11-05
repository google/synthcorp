# Store s02 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration unit temperature monitoring logged in `temperature_readings`; target <= 41°F. |
| Hot Holding | Heated display or holding unit monitoring logged in `temperature_readings`; target >= 135°F. |
| Sanitation Check | Periodic food prep and contact surface sanitation audit recorded in `sanitation_checks`. |
| Out-of-Range | A recorded temperature measurement breaching safe cold or hot holding target boundaries. |

## 2. Bespoke Metrics and Thresholds

- **Out-of-Range Frequency** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` from `temperature_readings` (384 total rows). Chain incidents: store 3 (1), store 7 (1), store 8 (1); Store s02 maintained 0 out-of-range readings.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` from `sanitation_checks`. The network recorded 96 completed checks between 2026-08-01 and 2026-08-06.
- **Critical Excursion Rate** = COUNT(`excursion_id`) from `temperature_excursions` divided by total readings. System baseline sits at 0.0% (0 rows in `temperature_excursions`).

## 3. Status and Outcome Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading or chemical test meets operational standards. | Yes |
| `FAIL` | Temperature reading out of range; requires equipment recalibration. | No |
| `COMPLETED` | Sanitation audit fully executed and signed off (96 rows in table). | Yes |
| `SKIPPED` | Scheduled shift sanitation checklist omitted or missed. | No |

## 4. Reporting Caveats

- Store s02 had zero temperature deviations; out-of-range events across 384 `temperature_readings` were confined to store 3 (1), store 7 (1), and store 8 (1).
- Completed records in `sanitation_checks` (96 rows) strictly cover the operational window from 2026-08-01 through 2026-08-06.
- Daily views `view_food_safety_log_summary_*` yield variable daily row counts: 2 rows on 2026-08-01, 1 row on 2026-08-02 and 2026-08-03, and 3 rows each on 2026-08-04, 2026-08-05, and 2026-08-06.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows because single out-of-range events did not persist beyond the excursion threshold.