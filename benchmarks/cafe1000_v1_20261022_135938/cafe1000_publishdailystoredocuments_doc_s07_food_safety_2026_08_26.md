# Store s07 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage units logged in `temperature_readings` to prevent bacterial growth. |
| Hot Holding | Heated display and staging equipment logged in `temperature_readings` prior to service. |
| Sanitation Check | Periodic hygiene and cleaning audit recorded in `sanitation_checks`. |
| Out of Range | Temperature reading exceeding maximum cold limits or falling below minimum hot thresholds. |

## Metric Formulas and Thresholds

- **Cold Holding Violation Rate** = COUNT(`reading_id`) WHERE `temp_value` > 41.0°F AND `unit_type` = 'refrigeration' ÷ COUNT(`reading_id`). Reads `temperature_readings.temp_value`.
- **Hot Holding Violation Rate** = COUNT(`reading_id`) WHERE `temp_value` < 135.0°F AND `unit_type` = 'hot_holding' ÷ COUNT(`reading_id`). Reads `temperature_readings.temp_value`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status` = 'PASS' ÷ COUNT(`check_id`). Reads `sanitation_checks.status`.
- **Finding Resolution Count** = COUNT(`finding_id`) WHERE `resolved_at` IS NOT NULL. Reads `inspection_findings.finding_id`.

## Status and Result Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Reading or checklist item within target safety parameters. | Yes |
| `FAIL` | Reading out of tolerance; logged in operational review. | No |
| `COMPLETE` | Sanitation cycle finished and logged during shift. | Yes |
| `INCOMPLETE` | Scheduled sanitation routine missed or aborted. | No |

## Reporting Caveats

- Systemwide `temperature_readings` has 1,665 rows and `sanitation_checks` has 416 rows (operational window 2026-08-01 to 2026-08-26), but `temperature_excursions` and `corrective_actions` contain 0 rows.
- Daily food safety views yield 0 records on dates 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26.
- Official external evaluations show exactly 1 record in `health_inspections` (2026-08-10 10:00:00) with 3 associated rows in `inspection_findings` (2026-08-11).
- Store s07 registers 2,102 tickets ($24,084.80) in `pos_s07_tickets`; queries joining food safety logs to store revenue must join on store key `s07` rather than POS terminal identifiers.