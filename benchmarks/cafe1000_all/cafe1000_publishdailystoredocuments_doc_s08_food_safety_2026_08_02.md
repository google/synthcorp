# Food Safety Log Monitoring Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment maintained at or below 41°F. |
| Hot Holding | Equipment holding prepared hot food maintained at or above 135°F. |
| Excursion | Logged temperature reading outside safe operational thresholds. |
| Sanitation Check | Daily task record verifying food contact surface sanitization. |

## Bespoke Metric Formulas & Thresholds

- **Out-of-Range Readings** = COUNT(`reading_id`) WHERE `reading_value` outside target range; reads `temperature_readings.reading_value`.
- **Sanitation Completion Rate** = COUNT(`check_id`) completed ÷ target checks; reads `sanitation_checks.status`.
- **Cold Holding Threshold** = `temperature_readings.temperature` ≤ 41.0°F; readings > 41.0°F flag out-of-range.
- **Hot Holding Threshold** = `temperature_readings.temperature` ≥ 135.0°F; readings < 135.0°F flag out-of-range.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Temperature or sanitation check meets standard threshold. | Yes |
| `FAIL` | Reading out of range; requires remediation. | No |
| `COMPLETED` | Scheduled sanitation routine performed and signed off. | Yes |

## Reporting Caveats

- For Store s08 food safety monitoring, query `temperature_readings` (128 total rows logged across 2026-08-01 through 2026-08-02) alongside `sanitation_checks` (32 completed rows).
- Only one reading is flagged out of range across all units: `store_id = 5` with `out_of_range_count = 1`; Store s08 has 0 out-of-range readings.
- Formally tracked incident tables `temperature_excursions` and `corrective_actions` contain 0 rows; excursions must be calculated directly from `temperature_readings`.
- Aggregate views report 2 rows in `view_food_safety_log_summary_2026_08_01` and 1 row in `view_food_safety_log_summary_2026_08_02`.