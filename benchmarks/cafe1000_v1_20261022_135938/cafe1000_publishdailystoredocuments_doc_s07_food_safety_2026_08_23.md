# Store s07 Food Safety Log Summary

Operational reference for store s07 food safety compliance, monitoring refrigeration, hot holding temperatures, and sanitation checks through simulation timestamp 2026-08-23 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` (1,473 chain-wide records) tracking refrigeration units and hot holding stations. |
| Sanitation Check | Periodic store hygiene and station cleaning task logged in `sanitation_checks` (368 chain-wide records, 2026-08-01 to 2026-08-23). |
| Excursion | Out-of-spec temperature reading exceeding safe holding limits. Table `temperature_excursions` contains 0 records. |
| Corrective Action | Remediated excursion or sanitation failure. Table `corrective_actions` contains 0 records. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Compliance Limit**: Internal refrigeration reading must not exceed 41.0°F (tracked in `temperature_readings.temperature`).
- **Hot Holding Compliance Limit**: Internal hot holding reading must remain at or above 135.0°F (tracked in `temperature_readings.temperature`).
- **Daily Food Safety Score**: Aggregated in `ops_mart_food_safety_daily` (129 rows, operational window 2026-08-12 to 2026-08-22); flags days with 0 unresolved excursions.
- **Out of Range Count**: Computed as count of readings where cold holding > 41.0°F or hot holding < 135.0°F; for store s07 in published summary views (`view_food_safety_log_summary_YYYY_MM_DD`), logged excursions evaluate to `[]`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation checklist verified and closed on schedule. | Yes |
| `PENDING` | Active sanitation routine within open shift window. | No |
| `MISSED` | Sanitation task not executed within shift schedule. | No |
| `IN_SPEC` | Holding temperature reading falls within defined limits. | Yes |
| `OUT_OF_SPEC` | Temperature breach requiring immediate corrective action. | No |

## 4. Reporting Caveats

- Daily views `view_food_safety_log_summary_YYYY_MM_DD` report 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows chain-wide; all logged readings in `temperature_readings` for s07 recorded zero unhandled excursions (`[]`).
- Chain health inspection records (`health_inspections`, 1 row) date to 2026-08-10 10:00:00 with 3 logged findings in `inspection_findings` dated 2026-08-11.
- Equipment monitoring links across 120 assets in `equipment` (baseline 2026-07-15) and 48 filter logs in `water_filter_changes` (2026-08-07 to 2026-08-21).