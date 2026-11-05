# Store s05 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring across operational stores, covering 704 temperature readings and 176 sanitation checks (2026-08-01 through 2026-08-11).

## Terminology

| Term | Definition |
| --- | --- |
| Out of Range | Temperature reading falling outside standard refrigeration (33°F–40°F) or hot holding (≥135°F) safe thresholds. |
| Sanitation Check | Periodic food contact surface, sanitizing bucket, and station verification logged in `sanitation_checks`. |
| Excursion | Severe temperature breach requiring immediate corrective action logged in `temperature_excursions` (0 active rows). |

## Bespoke Metrics & Formulas

- **Refrigeration Breach Count** = COUNT(`temperature_readings.id`) WHERE `store_id = 1` AND reading is outside operational boundaries. Store `s05` (`store_id = 1`) recorded `out_of_range_count = 1`.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.id`) completed ÷ scheduled checks across the reporting cycle. Total completed records = 176.
- **Equipment Incident Rate** = COUNT(`incident_reports.id`) logged for food safety or temperature failures. System-wide volume = 17 across all locations.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `store_id = 1` | Identifier mapped to store s05 temperature evaluation. | Yes |
| `out_of_range_count = 1` | Single logged temperature reading deviation for Store 1. | Yes |
| `COMPLETED` | Sanitation check executed and verified in `sanitation_checks`. | Yes |

## Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows in the current simulation state despite Store 1 having 1 out-of-range reading.
- Health inspections contain 1 log (`health_inspections` on 2026-08-10 10:00:00) with 3 records in `inspection_findings` on 2026-08-11.
- Daily food safety views vary by reporting snapshot (`view_food_safety_log_summary_2026_08_07` has 0 rows; 2026-08-10 has 4 rows; 2026-08-11 has 1 row).
- Operational equipment logs track 120 total pieces across stores, with 16 water filter changes executed on 2026-08-07.