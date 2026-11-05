# Equipment Incident & Maintenance Report (Day 5, 2026-08-05 09:00:00)

Database state at `2026-08-05 09:00:00`: 15 `equipment` rows (commissioned `2026-05-03`), 4 `service_vendors` rows, 2 `incident_reports` rows, 1 `maintenance_work_orders` row, and 10 `grinder_calibrations` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Equipment Breakdown | Operational failure logged in `incident_reports` with `incident_type = 'equipment_failure'`. |
| Emergency Work Order | Vendor dispatch tracked in `maintenance_work_orders` linking `equipment_id` and `service_vendor_id`. |
| Out-of-Service Downtime | Elapsed hours between `opened_ts` and `closed_ts`, stored in `downtime_hours`. |
| Calibration Verification | Post-repair pressure recalibration on the work order; `grinder_calibrations` tracks extraction window (`26.0` to `30.0`). |

## 2. Metrics & Incident Record

- **Total Downtime Hours** = `SUM(downtime_hours)` from `maintenance_work_orders` WHERE `wo_status = 'completed'`. Current total: `3` hours (`2026-08-05 09:00:00` to `2026-08-05 12:00:00`).
- **Total Repair Cost** = `SUM(repair_cost)` from `maintenance_work_orders` WHERE `wo_status = 'completed'`. Current total: `$420.00` (`repair_cost = 420.0`).
- **Hourly Repair Rate** = `repair_cost / downtime_hours` (`420.0 / 3 = $140.00` per hour).
- **Day 5 Breakdown (`incident_id = 2`, `work_order_id = 1`)**: `Linea PB Espresso Machine` (`equipment_id = 1`, logged at `2026-08-05 09:00:00`) suffered a grouphead solenoid valve failure and steam boiler pressure regulation fault. Assigned vendor `Pacific Espresso Service` (`service_vendor_id = 1`) replaced the solenoid valve and recalibrated boiler pressure.

## 3. Status & Category Encodings

| Table.Column | Stored Value | Meaning | Counts in Maintenance KPIs |
| --- | --- | --- | --- |
| `incident_reports.incident_type` | `equipment_failure` | Mechanical or electrical unit breakdown (1 of 2 `incident_reports` rows). | Yes |
| `equipment.equipment_type` | `espresso_machine` | Primary espresso extraction unit (`equipment_id = 1`). | Yes |
| `maintenance_work_orders.wo_status` | `completed` | Vendor repair finished, pressure recalibrated, and unit restored. | Yes |

## 4. Reporting Caveats

- `incident_reports` has 2 rows total, but `maintenance_work_orders` has only 1 row (`work_order_id = 1`); join on `incident_ts = opened_ts` or filter `incident_type = 'equipment_failure'` to isolate equipment incidents.
- The $420.00 repair cost on `2026-08-05` is not yet posted to `journal_entries` (29 rows, latest `2026-08-04`) or `ap_payments` (0 rows).
- Post-repair boiler pressure calibration is recorded in `incident_resolution` text, whereas `grinder_calibrations` (10 rows) only logs grinder timing (`26.0`–`30.0`) and `water_filter_changes` has 0 rows.