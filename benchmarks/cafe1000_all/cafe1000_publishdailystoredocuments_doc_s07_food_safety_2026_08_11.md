# Store Food Safety Log Reference — Store s07

Operational monitoring window: 2026-08-01 to 2026-08-11 15:30:00. Chain log totals: 704 `temperature_readings` and 176 `sanitation_checks`.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Check | Cold holding log verifying unit temperature remains ≤ 40.0°F. |
| Hot Holding Check | Hot storage monitoring verifying unit temperature remains ≥ 140.0°F. |
| Sanitation Check | Scheduled facility sanitation verification logged in `sanitation_checks`. |
| Out of Range Reading | Any temperature excursion where recorded values violate holding criteria. |

## Bespoke Metric Formulas and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE (`unit_type = 'REFRIGERATION'` AND `temperature_f > 40.0`) OR (`unit_type = 'HOT_HOLDING'` AND `temperature_f < 140.0`); records `store_id = 1` with `out_of_range_count = 1`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`); benchmark threshold is 1.00 (100%).
- **Excursion Severity Flag** = 1 if `temperature_f > 45.0` (cold holding) or `temperature_f < 130.0` (hot holding) using `temperature_readings.temperature_f`; 0 otherwise.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `PASS` | Temperature reading within allowable holding thresholds. | Yes |
| `OUT_OF_RANGE` | Excursion logged (e.g. `out_of_range_count = 1` for `store_id = 1`). | No |
| `MISSED` | Scheduled log interval expired without logged values. | No |

## Reporting Caveats

- For Store s07 reporting queries, map operational logs via `store_id = 1`, which reflects `out_of_range_count = 1` during the observation period.
- Chain-wide `temperature_readings` total 704 rows and `sanitation_checks` total 176 rows across 20 stores between 2026-08-01 and 2026-08-11.
- `view_food_safety_log_summary_2026_08_11` contains 1 aggregated record up to snapshot cutoff 2026-08-11 15:30:00.
- External audits show 1 row in `health_inspections` (dated 2026-08-10 10:00:00) with 3 related records in `inspection_findings` logged on 2026-08-11.