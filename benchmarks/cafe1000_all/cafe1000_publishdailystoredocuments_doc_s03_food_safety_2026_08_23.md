# Store s03 Food Safety Log Summary

Operational reference for refrigeration monitoring, hot holding compliance, and daily sanitation logs across store s03 through 2026-08-23 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring for dairy and perishables in storage locations. |
| Hot Holding | Batch temperature monitoring for prepared hot items and service equipment. |
| Excursion | Any recorded temperature falling outside mandated safe holding thresholds. |
| Sanitation Check | Scheduled daily hygiene and surface disinfection verification record. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Safe Range**: Temperature must register between 33.0°F and 41.0°F; flagged as out-of-range if `temperature_readings.temperature_f > 41.0`.
- **Hot Holding Safe Range**: Temperature must maintain ≥ 135.0°F; flagged as out-of-range if `temperature_readings.temperature_f < 135.0`.
- **Daily Check Compliance Rate** = COUNT(`sanitation_checks.check_id` WHERE `status = 'COMPLETED'`) ÷ scheduled checks; baseline evaluated across 368 total records between 2026-08-01 and 2026-08-23.
- **Out-of-Range Count** = COUNT(`temperature_readings.reading_id`) evaluated against equipment safe thresholds; network tracked across 1,473 total records.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation or manual temperature check successfully performed. | Yes |
| `MISSED` | Check not performed within the assigned shift template window. | No |
| `EXCURSION` | Temperature recorded outside safe parameters. | No |
| `RESOLVED` | Out-of-range event remediated by equipment adjustment or service vendor. | Yes |

## 4. Reporting Caveats

- The dedicated `temperature_excursions` and `corrective_actions` tables contain 0 rows; all excursion analysis must be queried directly from `temperature_readings` (1,473 rows) or `iot_alerts` (46 rows).
- Summary view `view_food_safety_log_summary_*` returns 0 rows on five dates: 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Mart table `ops_mart_food_safety_daily` covers 129 rows spanning only 2026-08-12 through 2026-08-22; logs prior to 2026-08-12 require direct joins to base log tables.
- One external health inspection occurred on 2026-08-10 at 10:00:00 (`health_inspections`), resulting in 3 logged items in `inspection_findings` dated 2026-08-11.