# Store s03 Food Safety Log Summary & Monitoring Reference

Operational monitoring reference for Store s03 refrigeration, hot holding, and sanitation compliance across the 2026-08-01 to 2026-08-17 window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitored via `temperature_readings`. |
| Hot Holding | Heated storage maintained above bacterial growth temperatures. |
| Out-of-Range Event | Temperature log breaching defined equipment thresholds. |
| Sanitation Check | Facility hygiene verification logged in `sanitation_checks`. |

## 2. Metric Formulas & Thresholds

- **Cold Holding Breach Threshold**: `temperature` > 41.0°F in `temperature_readings` for refrigeration units.
- **Hot Holding Breach Threshold**: `temperature` < 135.0°F in `temperature_readings` for warming equipment.
- **Out-of-Range Count**: `COUNT(*)` WHERE reading exceeds range limits. Store 3 (`store_id = 3`) has `out_of_range_count = 1`; Store 4 (`store_id = 4`) has `out_of_range_count = 1`.
- **Sanitation Log Volume**: `COUNT(*)` in `sanitation_checks`; exactly 272 checks completed network-wide between 2026-08-01 and 2026-08-17.

## 3. Monitoring Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Reading or checklist fully within safe operational limits. | Yes |
| `CORRECTED` | Out-of-range value corrected immediately on-site. | Yes |
| `FAIL` | Reading breached threshold without on-shift remediation. | No |
| `MISSED` | Required log window passed without recorded measurement. | No |

## 4. Reporting Caveats

- Chain-wide temperature logs total 1,088 rows in `temperature_readings`, with exactly 1 out-of-range incident logged for `store_id = 3` and 1 for `store_id = 4`.
- View `view_food_safety_log_summary` returns 0 rows on 2026-08-07, 2026-08-13, and 2026-08-15; queries joining daily logs must use outer joins.
- Aggregated food safety history in `ops_mart_food_safety_daily` is populated for 62 rows covering 2026-08-12 through 2026-08-16 only.
- Equipment IDs join to `equipment` (120 active units); unmapped sensors post with NULL equipment keys and must be excluded from equipment-level rollups.