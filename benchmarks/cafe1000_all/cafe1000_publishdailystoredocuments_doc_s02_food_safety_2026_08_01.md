# Store Food Safety Log Summary: Refrigeration & Sanitation Monitoring

Operational snapshot as of 2026-08-01 15:30:00 covering 64 `temperature_readings`, 16 `sanitation_checks`, and 2 aggregated summary rows in `view_food_safety_log_summary_2026_08_01`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration unit temperature monitoring recorded in `temperature_readings`. |
| Hot Holding | Cooked/held product heating verification stored in `temperature_readings`. |
| Sanitation Check | Scheduled facility sanitation task recorded in `sanitation_checks`. |
| Out-of-Range Reading | Temperature reading that breaches critical food safety threshold limits. |

## 2. Bespoke Metrics & Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) in `temperature_readings` where temperature falls outside safe boundaries. Exactly 2 store events logged: store_id 1 (1 reading) and store_id 4 (1 reading).
- **Sanitation Check Total** = COUNT(`check_id`) in `sanitation_checks`. 16 checks executed and logged on 2026-08-01 across operational units.
- **Reading Compliance Rate** = (COUNT(`reading_id`) − out_of_range_count) ÷ COUNT(`reading_id`) from `temperature_readings`. Evaluated against 64 total readings.

## 3. Status and Reading Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure fully executed and logged; 16 rows. | Yes |
| `IN_RANGE` | Equipment reading satisfies temperature boundary requirements. | Yes |
| `OUT_OF_RANGE` | Temperature excursion recorded; flagged in store_id 1 and 4. | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows; all out-of-range events must be derived directly from `temperature_readings` or `view_food_safety_log_summary_2026_08_01`.
- Store s02 shows completed sanitation logs and zero out-of-range temperature excursions on 2026-08-01.
- `health_inspections` and `inspection_findings` have 0 rows; external audit data does not augment internal logs for this date.
- All 16 `sanitation_checks` and 64 `temperature_readings` apply strictly to the 2026-08-01 operating window.