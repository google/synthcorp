# Store s06 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | A record in `temperature_readings` exceeding holding limits. |
| Refrigeration Holding | Cold storage monitoring requiring unit temperatures ≤ 41.0°F. |
| Hot Holding | Hot food monitoring requiring unit temperatures ≥ 135.0°F. |
| Sanitation Check | A completed maintenance or hygiene verification row in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Out of Range Count** = `COUNT(*)` from `temperature_readings` where `reading_value` violates holding limits. Estate-wide out-of-range count equals 2: `store_id = 3` (1 reading) and `store_id = 8` (1 reading); Store s06 has 0 out-of-range readings.
- **Sanitation Checks Completed** = `COUNT(*)` from `sanitation_checks` between 2026-08-01 and 2026-08-21 (estate total: 336 rows).
- **Refrigeration Threshold** = `temperature_readings.temp_value` ≤ 41.0°F.
- **Hot Holding Threshold** = `temperature_readings.temp_value` ≥ 135.0°F.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Reading or check meets temperature and hygiene standards. | Yes |
| `FAIL` | Out-of-range temperature or missed sanitation item. | No |
| `CORRECTED` | Immediate corrective intervention applied on-shift. | Yes |

## 4. Reporting Caveats

- Total logged temperature checks across all units count 1,345 rows in `temperature_readings`; Store s06 maintains zero out-of-range entries.
- Active system logs show out-of-range events isolated strictly to `store_id = 3` (1 count) and `store_id = 8` (1 count).
- Formal health inspection records track 1 event on 2026-08-10 10:00:00 with 3 items in `inspection_findings` dated 2026-08-11.
- Food safety daily mart rollups in `ops_mart_food_safety_daily` account for 107 records across 2026-08-12 through 2026-08-20.