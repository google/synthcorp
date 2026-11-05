# Store Food Safety Log Reference

Operational monitoring window: 2026-08-01 to 2026-08-22 across 1,409 `temperature_readings` and 352 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Unit temperature logged in `temperature_readings` falling outside refrigeration or hot holding boundaries. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` verifying station sanitizer levels and surface cleaning. |
| Holding Unit | Monitored asset in `equipment` assigned to cold storage or warming service lines. |

## 2. Bespoke Metrics & Thresholds

- **Temperature Excursion Count** = `COUNT(reading_id)` where temperature breaches equipment set limits. Ground truth: `store_id = 2` recorded 1 out-of-range reading; `store_id = 4` recorded 1 out-of-range reading; Store s01 recorded 0.
- **Sanitation Completion Rate** = `COUNT(check_id WHERE status = 'COMPLETED')` ÷ `COUNT(check_id)`. Target is 1.0 (100%). Database contains 352 completed checks.
- **Refrigeration Hold Threshold** = Unit temperature stored in `temperature_readings.temp_value` must be ≤ 40.0°F.
- **Hot Holding Threshold** = Unit temperature stored in `temperature_readings.temp_value` must be ≥ 140.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature or sanitizer level verified within legal limits. | Yes |
| `FAIL` | Reading out of range; requires corrective action (store 2: 1, store 4: 1). | No |
| `COMPLETED` | Sanitation procedure executed and signed off (352 total rows). | Yes |
| `MISSED` | Scheduled log omitted during designated daypart audit window. | No |

## 4. Reporting Caveats

- Store s01 maintained 100% in-range holding across all logged sessions; out-of-range incidents in this reporting period are confined entirely to Store 2 (`store_id = 2`) and Store 4 (`store_id = 4`).
- Daily safety summary views (`view_food_safety_log_summary_*`) return 0 rows for dates 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- The 3 inspection findings in `inspection_findings` (dated 2026-08-11) trace to the single network inspection event logged on 2026-08-10 10:00:00 in `health_inspections`.