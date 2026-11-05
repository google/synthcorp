# Store s07 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Cold holding unit temperature capture in `temperature_readings` (target ≤ 41°F). |
| Hot Holding Log | Hot food preservation temperature capture in `temperature_readings` (target ≥ 135°F). |
| Sanitation Check | Routine hygiene verification logged in `sanitation_checks`. |
| Out-of-Range Reading | Entry in `temperature_readings` exceeding designated equipment safety thresholds. |

## Bespoke Metrics

- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` in `temperature_readings`; filtered for Store s07 (`store_id = 6`), total equals 1.
- **Sanitation Check Total** = COUNT(`check_id`) from `sanitation_checks` between 2026-08-01 and 2026-08-18 (288 rows across all network stores).
- **Temperature Monitoring Volume** = COUNT(`reading_id`) logged across all units in `temperature_readings` (1,152 network records).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and recorded | Yes |
| `PASS` | Temperature within acceptable operating band | Yes |
| `FAIL` | Out-of-range temperature recorded (1 incident for `store_id = 6`) | No |
| `MISSED` | Mandatory check window closed without entry | No |

## Reporting Caveats

- Store s07 maps directly to `store_id = 6` for temperature logs, which accounts for 1 out-of-range reading.
- Tables `temperature_excursions` and `corrective_actions` contain 0 rows; out-of-range events do not produce automated downstream exception rows.
- The reporting aggregate table `ops_mart_food_safety_daily` covers 74 rows spanning 2026-08-12 to 2026-08-17; queries for prior dates must target base tables `temperature_readings` and `sanitation_checks`.
- External compliance tables record 1 event in `health_inspections` (2026-08-10 10:00:00) and 3 rows in `inspection_findings` (2026-08-11).