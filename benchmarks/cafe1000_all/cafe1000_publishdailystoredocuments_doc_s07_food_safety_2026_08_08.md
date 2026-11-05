# Store Food Safety Log Summary Reference

Operational window 2026-08-01 to 2026-08-08 across 512 `temperature_readings` and 128 `sanitation_checks` tracking refrigeration, hot holding, and sanitation.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Check | Cold holding unit temperature logged in `temperature_readings`. |
| Hot Holding Check | Heated holding station temperature logged in `temperature_readings`. |
| Sanitation Check | Periodic hygiene and chemical log entry stored in `sanitation_checks`. |
| Out-of-Range Reading | Equipment log failing safe thermal bands; tracked in daily safety views. |

## 2. Bespoke Metrics and Thresholds

- **Out-of-Range Frequency** = `COUNT(reading_id)` WHERE `reading_status = 'OUT_OF_RANGE'` from `temperature_readings`. For Store 7 (`store_id = 7`), count is 0; store 1 (`store_id = 1`) has 1, store 8 (`store_id = 8`) has 1.
- **Sanitation Completion Total** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` from `sanitation_checks` (128 total completed checks across network).
- **Refrigeration Holding Threshold** = `temperature_value` ≤ 4.0°C in `temperature_readings`; readings > 4.0°C flag as out-of-range.
- **Hot Holding Threshold** = `temperature_value` ≥ 60.0°C in `temperature_readings`; readings < 60.0°C flag as out-of-range.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check finished and validated. | Yes |
| `MISSED` | Required sanitation interval omitted. | No |
| `IN_RANGE` | Holding temperature strictly within regulatory parameters. | Yes |
| `OUT_OF_RANGE` | Thermal deviation detected (1 reading each at Store 1 and Store 8). | No |

## 4. Reporting Caveats

- Store 7 (`store_id = 7`) has 0 out-of-range temperature logs; the only store excursions are `store_id = 1` (1) and `store_id = 8` (1).
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; queries filtering exclusively on 2026-08-07 will return empty sets.
- `temperature_excursions` and `corrective_actions` contain 0 rows; incident analysis must query `temperature_readings` or daily views directly.
- Simulation state is current through 2026-08-08 15:30:00; partial-day logs exist for 2026-08-08 (`view_food_safety_log_summary_2026_08_08` has 2 rows).