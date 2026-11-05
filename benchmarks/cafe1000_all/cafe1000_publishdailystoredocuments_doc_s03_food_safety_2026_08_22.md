# Store s03 Food Safety Log Reference

Operational monitoring log covering refrigeration, hot holding, and sanitation checks across 1,409 `temperature_readings` and 352 `sanitation_checks` between 2026-08-01 and 2026-08-22.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Unit temperature log stored in `temperature_readings` (1,409 total records). |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (352 records). |
| Holding Excursion | Reading violating cold holding (<= 40°F) or hot holding (>= 140°F) criteria. |
| Food Safety Summary | Pre-aggregated daily store status recorded in `ops_mart_food_safety_daily` (118 rows). |

## 2. Metrics & Thresholds

- **Cold Holding Threshold** = `temperature_readings.temperature_value` <= 40.0°F.
- **Hot Holding Threshold** = `temperature_readings.temperature_value` >= 140.0°F.
- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Store 2 recorded 1 out of range reading; Store 4 recorded 1 out of range reading; Store 3 (`s03`) logged 0 out of range readings.
- **Sanitation Completion Total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'`; exactly 352 records completed between 2026-08-01 and 2026-08-22.

## 3. Status Encodings

| Stored value | Meaning | Food safety compliant |
| --- | --- | --- |
| `PASS` | Temperature reading within legal refrigeration/hot holding boundaries. | Yes |
| `FAIL` | Out-of-range temperature reading logged. | No |
| `COMPLETED` | Mandatory sanitization protocol logged and executed. | Yes |

## 4. Reporting Caveats

- Out-of-range temperature readings are limited to `store_id = 2` (count: 1) and `store_id = 4` (count: 1); store `s03` maintained zero out-of-range logs.
- `ops_mart_food_safety_daily` spans 2026-08-12 to 2026-08-21 (118 rows); reporting prior to 2026-08-12 must query base table `temperature_readings`.
- Exactly 1 health inspection exists (`health_inspections`, dated 2026-08-10 10:00:00) with 3 records in `inspection_findings`.
- All timestamps reflect operational activity through cutoff 2026-08-22 15:30:00.