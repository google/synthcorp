# Head Office DC Daily Throughput Reference (2026-08-11 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical supplier intake logged in `dc_receipts` (31 records) and `dc_receipt_lines` (31 records). |
| Putaway | Staged inventory transfer recorded in `dc_putaways` (31 records) into designated `dc_bins` (120 bins across 6 `dc_zones`). |
| Pick Wave | Batch order fulfillment run logged in `pick_waves` (11 records) grouping discrete `pick_tasks` (135 tasks). |
| Replenishment Dispatch | Store shipment transfer logged in `shipments_to_stores` (135 shipments) over scheduled `delivery_routes` (3 routes). |

## Metric Formulas and Thresholds

- **Pick Task Completion Rate** = COUNT(`pick_tasks.task_id` WHERE `status = 'COMPLETED'`) / COUNT(`pick_tasks.task_id`); standard target is 1.00 across all 11 `pick_waves`.
- **Putaway Execution Ratio** = COUNT(`dc_putaways.putaway_id`) / COUNT(`dc_receipt_lines.line_id`); target is 1.00 (31 putaways against 31 inbound lines).
- **Replenishment Fill Rate** = SUM(`shipment_lines.shipped_qty`) / SUM(`store_replenishment_lines.ordered_qty`); evaluated across 135 `store_replenishment_orders`.
- **Fleet Active Utilization** = COUNT(DISTINCT `route_stops.route_id`) / COUNT(`fleet_vehicles.vehicle_id`); baseline is 0.75 (3 active `delivery_routes` across 4 `fleet_vehicles`).

## Status Encodings

| Stored Value | Meaning | Counts Toward Throughput |
| --- | --- | --- |
| `COMPLETED` | Pick task, putaway, or wave fully executed | Yes |
| `DISPATCHED` | Store shipment released to line-haul carrier or fleet | Yes |
| `RECEIVED` | Supplier delivery offloaded and acknowledged on dock | Yes |
| `CANCELLED` | Order line or task revoked prior to staging | No |

## Reporting Caveats

- `dc_daily_throughput` aggregates exactly 11 operating days spanning 2026-08-01 through 2026-08-11.
- Outbound replenishment exhibits single-task mapping: exactly 135 `store_replenishment_orders`, 135 `store_replenishment_lines`, 135 `pick_tasks`, and 135 `shipments_to_stores`.
- Inbound flow has a 1:1 line structure: 31 `dc_receipts`, 31 `dc_receipt_lines`, and 31 `dc_putaways`.
- Fixed transport allocation covers 8 `route_stops` distributed across 3 `delivery_routes`, leaving 1 spare unit among 4 `fleet_vehicles`.