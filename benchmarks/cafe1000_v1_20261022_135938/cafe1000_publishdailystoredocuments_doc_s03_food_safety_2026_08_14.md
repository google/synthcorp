# Store s03 Food Safety Log Summary

Operational reference for refrigeration, hot holding, and sanitation logging for Store 3 (`store_id = 3`) through 2026-08-14 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings`. |
| Hot Holding | Heated display and storage monitoring logged in `temperature_readings`. |
| Sanitation Check | Routine sanitation task execution logged in `sanitation_checks`. |
| Out of Range | Temperature reading failing defined cold or hot holding critical limits. |

## 2. Bespoke Formulas & Thresholds

- **Cold Holding Threshold**: `reading_temp` > 41.0°F marks refrigeration out of range (`equipment_type = 'refrigeration'`).
- **Hot Holding Threshold**: `reading_temp` < 135.0°F marks hot holding out of range (`equipment_type = 'hot_holding'`).
- **Out of Range Count**: SUM(`is_out_of_range`) from `temperature_readings` where `store_id = 3`. For Store s03, `out_of_range_count = 1`.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks`) where `status = 'COMPLETED'` divided by scheduled checks.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Holding temperature within safe operational limits | Yes |
| `OUT_OF_RANGE` | Holding temperature breached tolerance limits (Store s03: 1 event) | No |
| `COMPLETED` | Sanitation check performed and signed off | Yes |
| `MISSED` | Sanitation check window passed without recorded inspection | No |

## 4. Reporting Caveats

- Systemwide tables contain 896 rows in `temperature_readings` and 224 rows in `sanitation_checks` covering 2026-08-01 to 2026-08-14.
- Store 3 has exactly 1 out-of-range temperature record; however, `temperature_excursions` has 0 rows globally, meaning excursions are flagged solely within `temperature_readings`.
- `corrective_actions` has 0 rows populated; corrective actions following the single out-of-range reading must not be inner-joined.
- Reporting snapshots in `ops_mart_food_safety_daily` (26 total rows) run on closed business days; active logs up to 2026-08-14 15:30:00 exist only in the operational tables.