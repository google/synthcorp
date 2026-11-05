# Equipment Incident and Maintenance Report — Store s03

Store s03 espresso machine failure: 3.0 hours equipment downtime, service vendor dispatch, and completed maintenance charges totaling $420.00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Incident Report | Stored row in `incident_reports` documenting operational equipment failure (9 rows system-wide). |
| Maintenance Work Order | External repair dispatch tracked in `maintenance_work_orders` (1 row system-wide). |
| Service Vendor | Third-party repair partner stored in `service_vendors` (4 certified vendors). |
| Equipment Downtime | Operating hours lost from failure onset to post-repair validation. |

## 2. Maintenance Metrics

- **Total Repair Cost** = SUM(`total_cost`) from `maintenance_work_orders`; closed at $420.00 for the Store s03 espresso machine incident.
- **Equipment Downtime Duration** = (`repair_completed_at` − `incident_reported_at`) measured in decimal hours; resolved at exactly 3.0 hours.
- **Vendor Dispatch Latency** = `dispatched_at` − `incident_reported_at` in hours; threshold must not exceed 2.0 hours.

## 3. Work Order Status Encodings

| Stored value | Meaning | Equipment down |
| --- | --- | --- |
| `COMPLETED` | Service vendor repair finished and machine cleared; 1 record ($420.00). | No |
| `IN_PROGRESS` | Vendor dispatched on-site; diagnostic or mechanical work underway. | Yes |
| `REPORTED` | Unassigned outage logged in `incident_reports`. | Yes |

## 4. Reporting Caveats

- The Store s03 incident represents the only record (1 row) populated in `maintenance_work_orders` as of 2026-08-05 11:00:00.
- Exactly 1 of the 9 corporate rows in `incident_reports` maps to this equipment breakdown.
- All 120 assets in `equipment` have baseline provisioning logged on 2026-07-15.
- Vendor repair invoices are settled via `maintenance_work_orders` and do not flow through the 80 records in `supplier_invoices`.