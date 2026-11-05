# Store s06 Food Safety Log Reference

Operational monitoring window: 2026-08-01 to 2026-08-14. Store s06 corresponds to `store_id = 3`. Across the chain, `temperature_readings` has 896 records and `sanitation_checks` has 224 records.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring stored in `temperature_readings`. |
| Hot Holding | Cooked food thermal preservation checks logged in `temperature_readings`. |
| Sanitation Check | Scheduled store hygiene inspections tracked in `sanitation_checks`. |
| Excursion | Any recorded temperature outside regulatory threshold limits. |

## 2. Metric Formulas

- **Out of Range Count** = `COUNT(reading_id)` FROM `temperature_readings` WHERE `store_id = 3` AND `is_out_of_range = 1`; Store s06 equals 1 out-of-range reading.
- **Sanitation Completion Rate** = `COUNT(CASE WHEN status = 'COMPLETED' THEN 1 END)` ÷ `COUNT(*)` reading from `sanitation_checks`.
- **Chain Daily Safety Logs** = `COUNT(*)` FROM `ops_mart_food_safety_daily` (26 rows total for 2026-08-12 to 2026-08-13).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure executed and signed off. | Yes |
| `IN_RANGE` | Holding unit temperature within safe operating parameters. | Yes |
| `OUT_OF_RANGE` | Unit temperature violated threshold; store_id 3 has 1 count. | No |
| `PENDING` | Scheduled check awaiting employee verification. | No |

## 4. Reporting Caveats

- Queries filtering for Store s06 must join on `store_id = 3`; POS table `pos_s06_tickets` contains 1,067 tickets for this location.
- Food safety summary views on 2026-08-07 (`view_food_safety_log_summary_2026_08_07`) and 2026-08-13 have 0 rows.
- Health inspection data (`health_inspections`: 1 row on 2026-08-10 10:00:00; `inspection_findings`: 3 rows on 2026-08-11) is separate from daily in-store logs.
- Equipment-specific warnings map to `ops_mart_equipment_alerts` (4 rows, 2026-08-12 to 2026-08-13) rather than raw log tables.