# IoT Telemetry & Building Management Reference

As of 2026-08-01 08:00:00, the `iot_` schema controls 8 gateways and 24 devices across 20 stores and 120 equipment assets.

## Terminology

| Term | Definition |
| --- | --- |
| Gateway | Aggregation hub (`iot_gateways`, 8 rows) bridging field sensors to central telemetry. |
| Device | Telemetry end-node (`iot_devices`, 24 rows) mapped to physical equipment or store locations. |
| Device Type | Class specification (`iot_device_types`, 3 rows) defining sensor sensor profiles and payload structures. |
| Alert Rule | Metric threshold configuration (`iot_alert_rules`, 3 rows) evaluated against streaming signals. |

## Bespoke Metrics

- **Gateway Device Ratio** = COUNT(`iot_devices.device_id`) ÷ COUNT(DISTINCT `iot_gateways.gateway_id`). Baseline is exactly 3.00 (24 devices across 8 gateways).
- **IoT Equipment Attachment Rate** = COUNT(DISTINCT `iot_devices.equipment_id`) ÷ COUNT(`equipment.equipment_id`). Coverage is 20.0% (24 monitored units out of 120 total equipment rows).
- **Firmware Support Span** = DATEDIFF between MAX(`release_date`) and MIN(`release_date`) in `iot_firmware_versions`. Baseline span is 2025-11-15 to 2026-07-10 across 3 versions.

## Status and Severity Encodings

| Stored value | Meaning | Triggers Notification |
| --- | --- | --- |
| `CRITICAL` | Excursion breaches safety or operational shutdown limit. | Yes |
| `WARNING` | Drift detected outside normal operating tolerance. | Yes |
| `INFO` | Heartbeat, scheduled telemetry ping, or routine state event. | No |

## Reporting Caveats

- `iot_readings`, `iot_alerts`, `iot_connectivity_log`, `iot_calibration_events`, and `iot_maintenance_flags` contain 0 rows; all analytical metrics rely on static configuration tables.
- Legacy manual store sensor data is stored in `temperature_readings` (64 rows), not in `iot_readings` (0 rows).
- Only 8 gateways exist for 20 stores; at least 12 stores lack active IoT gateway telemetry.
- Energy metering is decoupled from `iot_devices`; facility power metrics query `energy_meters` (20 rows) and `energy_readings` (0 rows).