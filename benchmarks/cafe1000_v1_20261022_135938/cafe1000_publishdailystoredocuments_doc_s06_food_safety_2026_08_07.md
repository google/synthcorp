# Store s06 Food Safety Log Summary

Operational safety log reference for Store s06 covering 2026-08-01 through 2026-08-07 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled recording in `temperature_readings` for reach-in and walk-in cold storage units. |
| Hot Holding Log | Scheduled temperature recording in `temperature_readings` for warm prep and batch warming equipment. |
| Out of Range | Any logged reading exceeding safe threshold boundaries (`is_out_of_range = true`). |
| Sanitation Check | Daily verified station cleanliness and sanitization record stored in `sanitation_checks`. |

## 2. Bespoke Metrics

- **Refrigeration Compliance Rate** = COUNT(CASE WHEN `temperature_f` <= 41.0 THEN 1 END) ÷ COUNT(`reading_id`) in `temperature_readings` for cold equipment.
- **Hot Holding Compliance Rate** = COUNT(CASE WHEN `temperature_f` >= 135.0 THEN 1 END) ÷ COUNT(`reading_id`) in `temperature_readings` for warming equipment.
- **Out of Range Excursion Count** = SUM(CASE WHEN `is_out_of_range = true` THEN 1 ELSE 0 END) from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(CASE WHEN `status = 'COMPLETED'` THEN 1 END) ÷ COUNT(`check_id`) from `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off within scheduled window. | Yes |
| `IN_PROGRESS` | Checklist started by store associate but pending manager sign-off. | No |
| `MISSED` | Sanitation check window expired without associate submission. | No |
| `FLAGGED` | Temperature reading out of range, pending equipment re-check. | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows system-wide; temperature anomalies must be derived directly from `temperature_readings` (448 total rows chain-wide).
- `view_food_safety_log_summary_2026_08_07` contains 0 rows because roll-up pipelines run post-close after 15:30:00 simulation time.
- Automated IoT equipment logs (`iot_readings`: 3,360 rows, `iot_alerts`: 14 rows) operate independently from associate-entered manual logs in `temperature_readings`.
- Store s06 has 12 POS Z-reports across the 2026-08-01 to 2026-08-06 window; shift sanitation tasks correspond to active POS register sessions.