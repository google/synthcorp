# Store s05 Food Safety Log Reference

Operational monitoring state across 640 `temperature_readings` and 160 `sanitation_checks` recorded between 2026-08-01 and 2026-08-10.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding record in `temperature_readings` tracking storage units below 41°F. |
| Hot Holding Log | Thermal holding record in `temperature_readings` tracking warm holding above 135°F. |
| Sanitation Check | Station checklist in `sanitation_checks` logging protocol verification and completion. |
| Out-of-Range Excursion | Reading where monitored equipment breaches specified safe holding temperature limits. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = true`. Total system excursions equal 4 across stores 2, 5, 6, and 8 (Store s05 has 1).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`); 160 total sanitation checks executed fleet-wide.
- **Refrigeration Operating Bound** = `temperature_value` ≤ 41°F; logged values exceeding 41°F trigger an excursion.
- **Hot Holding Operating Bound** = `temperature_value` ≥ 135°F; logged values falling below 135°F trigger an excursion.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Task executed and logged within operational shift | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe holding temperature band | Yes |
| `PENDING` | Checklist interval scheduled but awaiting logging | No |

## 4. Temperature Excursion Distribution

| store_id | Store Identifier | out_of_range_count |
| --- | --- | --- |
| 2 | s02 | 1 |
| 5 | s05 | 1 |
| 6 | s06 | 1 |
| 8 | s08 | 1 |

## 5. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` has 0 rows; daily food safety queries for 2026-08-07 must scan `temperature_readings` directly.
- Store s05 has exactly 1 out-of-range temperature reading among the 4 total system incidents.
- A single health inspection occurred on 2026-08-10 10:00:00, generating 3 entries in `inspection_findings`.
- `sanitation_checks` contains exactly 160 rows covering 2026-08-01 to 2026-08-10; missing checks are not stored as explicit null rows.