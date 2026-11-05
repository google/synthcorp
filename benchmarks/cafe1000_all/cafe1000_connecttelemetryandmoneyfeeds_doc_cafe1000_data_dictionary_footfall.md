# Footfall & Guest Wi-Fi Data Dictionary Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Sensor Node | Overhead optical/thermal hardware in `footfall_sensors` (8 deployed units across 20 stores). |
| 5-Minute Bucket | Granular timestamped ingress/egress records stored in `footfall_counts_5min`. |
| Daily Traffic Rollup | Aggregate store-day traffic records stored in `footfall_daily`. |
| Captive Portal Signup | Customer guest authentication event recorded in `wifi_captive_portal_signups`. |

## 2. Metric Formulas and Thresholds

- **Net Traffic Inflow** = SUM(`in_count`) − SUM(`out_count`) from `footfall_counts_5min`; rolls up to `footfall_daily.total_inflow`.
- **Portal Conversion Rate** = COUNT(DISTINCT `wifi_captive_portal_signups.user_id`) ÷ COUNT(DISTINCT `wifi_sessions.mac_address`).
- **Store Capture Rate** = `wifi_sessions.session_count` ÷ `footfall_daily.total_inflow`; flag threshold when rate < 0.10.
- **Sensor Uptime Ratio** = SUM(CASE WHEN `footfall_sensor_health.status = 'ONLINE'` THEN `interval_seconds` ELSE 0 END) ÷ SUM(`interval_seconds`); alert triggered if < 0.95.

## 3. Status Encodings

| Stored value | Meaning | Counts toward footfall |
| --- | --- | --- |
| `ONLINE` | Sensor active and transmitting nominal telemetry | Yes |
| `DEGRADED` | Optical sensor lens obstructed or reporting frame drops | Yes |
| `OFFLINE` | Missing heartbeats in `footfall_sensor_health` (> 15 minutes) | No |
| `MAINTENANCE` | Hardware calibration or manual firmware update in progress | No |

## 4. Reporting Caveats

- As of 2026-08-01 08:00:00, 8 sensor records exist in `footfall_sensors`, while `footfall_counts_5min`, `footfall_daily`, `wifi_sessions`, `wifi_captive_portal_signups`, and `footfall_sensor_health` hold 0 rows.
- Exactly 8 of 20 stores have entries in `footfall_sensors`; analyses across all store locations must use `LEFT JOIN stores` to prevent excluding the 12 uninstrumented stores.
- MAC address randomization on mobile operating systems overstates discrete visitors in `wifi_sessions` unless reconciled against `wifi_captive_portal_signups.user_id`.
- Daily rollups in `footfall_daily` align with store operating hours in `America/Los_Angeles`, whereas `footfall_counts_5min` interval timestamps are recorded in UTC.