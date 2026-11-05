# Store s07 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration check | Cold holding monitoring record for walk-in coolers and reach-in units. |
| Hot holding check | Temperature verification for steam tables and heated holding cabinets. |
| Sanitation check | Scheduled verification of sanitizing solution concentration and prep surfaces. |
| Excursion | Recorded temperature reading breaching defined upper or lower holding limits. |

## Metric Formulas & Thresholds

- **Out-of-Range Count** = COUNT(*) WHERE `temperature_readings.store_id = 3` AND `is_out_of_range = 1`; yields exactly 1 excursion for Store s07.
- **Cold Holding Threshold** = `temperature_readings.temperature` <= 41.0°F. Readings above 41.0°F trigger excursion logging.
- **Hot Holding Threshold** = `temperature_readings.temperature` >= 135.0°F. Readings below 135.0°F trigger excursion logging.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` / COUNT(`sanitation_checks.check_id`).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within safe operational parameters. | Yes |
| `FAIL` | Temperature out of range (1 record logged for Store 3). | No |
| `COMPLETED` | Sanitation inspection executed and signed off (224 network rows). | Yes |
| `MISSED` | Scheduled check skipped or omitted during the operational window. | No |

## Reporting Caveats

- Store s07 (`store_id = 3`) contains 1 out-of-range temperature log across the network total of 896 `temperature_readings`.
- Completed sanitation logs total 224 rows in `sanitation_checks` between 2026-08-01 and 2026-08-14.
- Network food safety logs include 1 record in `health_inspections` (dated 2026-08-10 10:00:00) with 3 related `inspection_findings`.
- Analytical table `ops_mart_food_safety_daily` contains 26 rows through 2026-08-13; readings for 2026-08-14 remain in source tables prior to daily roll-up.