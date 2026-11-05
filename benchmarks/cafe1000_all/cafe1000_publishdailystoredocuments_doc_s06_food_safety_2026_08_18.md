# Store s06 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring for perishable goods; ceiling threshold is 41°F. |
| Hot Holding | Continuous thermal staging for heated items; floor threshold is 135°F. |
| Temperature Excursion | A logged event in `temperature_readings` where values breach safe equipment bounds. |
| Sanitation Check | Recurring facility hygiene audit logged within `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `store_id = 6` AND (`temp_f < min_safe_temp` OR `temp_f > max_safe_temp`); store s06 equals 1 out-of-range record.
- **Refrigeration Safe Range** = `temperature_readings.temp_f` between 33.0°F and 41.0°F for cold storage units.
- **Hot Holding Safe Range** = `temperature_readings.temp_f` ≥ 135.0°F for active warming units.
- **Sanitation Compliance Rate** = COUNT(`check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`check_id`) from `sanitation_checks`; target is 1.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading strictly within defined target range. | Yes |
| `EXCURSION` | Temperature reading outside safe threshold; triggers corrective action. | No |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `MISSED` | Required sanitation interval elapsed without record. | No |

## 4. Reporting Caveats

- Store 6 produced exactly 1 excursion (`out_of_range_count: 1`) across the network monitoring volume of 1,152 `temperature_readings` and 288 `sanitation_checks` (2026-08-01 through 2026-08-18).
- The network logged 1 `health_inspections` record on 2026-08-10 with 3 `inspection_findings` on 2026-08-11; confirm `store_id` before attributing inspection infractions to store 6.
- Table `ops_mart_food_safety_daily` aggregates 74 rows covering 2026-08-12 to 2026-08-17; reporting dates before 2026-08-12 require direct joins to `temperature_readings`.
- Snapshot views `view_food_safety_log_summary_YYYY_MM_DD` report zero rows on clean days (e.g., 2026-08-07, 2026-08-13, 2026-08-15), which represents zero open food safety violations rather than missing data.