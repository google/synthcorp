# Store s04 Food Safety Log Reference

Summary of refrigeration, hot holding, and sanitation monitoring across operational windows through 2026-08-25.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled temperature checks for cold holding units maintaining ≤ 41°F. |
| Hot Holding Log | Temperature verification for heated display units maintaining ≥ 135°F. |
| Sanitation Check | Routine station, equipment, and contact-surface hygiene verifications. |
| Excursion | Logged reading breaching cold holding (> 41°F) or hot holding (< 135°F) thresholds. |

## Metric Formulas and Thresholds

- **Cold Holding Excursion Count** = `COUNT(*)` FROM `temperature_readings` WHERE `unit_type = 'REFRIGERATION'` AND `temperature > 41.0`.
- **Hot Holding Excursion Count** = `COUNT(*)` FROM `temperature_readings` WHERE `unit_type = 'HOT_HOLDING'` AND `temperature < 135.0`.
- **Sanitation Completion Rate** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` ÷ total scheduled checks in `sanitation_checks`.
- **Store Out-of-Range Incidence** = `SUM(out_of_range_count)` grouped by `store_id`. Across the network, excursions total 3: `store_id: 1` (1), `store_id: 3` (1), `store_id: 6` (1); Store 4 (`store_id: 4` / `s04`) logged 0 excursions.

## Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Inspection or sanitation routine verified and logged within window. | Yes |
| `FLAGGED` | Temperature reading out of range; requires corrective maintenance action. | No |
| `MISSED` | Scheduled check window elapsed without recorded verification. | No |
| `PENDING` | Active check window open; verification not yet submitted. | No |

## Reporting Caveats

- Store s04 logged zero out-of-range readings across all 1,601 network temperature records; network excursions are strictly isolated to stores 1, 3, and 6.
- The `sanitation_checks` table comprises 400 completed network-wide checks spanning 2026-08-01 through 2026-08-25.
- Aggregated daily food safety compliance logs in `ops_mart_food_safety_daily` cover 153 rows between 2026-08-12 and 2026-08-24.
- POS transaction volume for Store s04 stands at 1,999 tickets ($22,629.96) across 48 Z-reports during the active reporting cycle.