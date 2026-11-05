# Head Office Distribution Centre Daily Throughput Reference

Throughput operational baseline as of 2026-08-27 16:00:00 across 1 distribution centre location (`dc_locations`), 6 warehouse zones (`dc_zones`), and 120 storage bins (`dc_bins`).

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound freight receipt record in `dc_receipts`; maps 1:1 to `dc_receipt_lines` and `dc_putaways` (73 total rows each). |
| Putaway | Confirmed transfer of received inventory into active `dc_bins`. |
| Pick Wave | Batched order fulfillment release in `pick_waves` (27 completed waves between 2026-08-01 and 2026-08-27). |
| Store Replenishment | Dedicated stock transfer order in `store_replenishment_orders` fulfilling retail replenishment lines. |
| Line-Haul Handoff | Dispatched store delivery transfer logged in `shipments_to_stores` via fleet vehicle routes. |

## Bespoke Metric Formulas

- **Wave Picking Completion Rate** = COUNT(`pick_tasks.task_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`pick_tasks.task_id`), evaluated across 332 pick tasks. Target threshold ≥ 98.0%.
- **Dock-to-Bin Velocity** = AVG(`dc_putaways.completed_at` − `dc_receipts.received_at`) for confirmed putaways across 73 putaway events. Target threshold ≤ 120 minutes.
- **Store Fill Rate** = SUM(`shipment_lines.shipped_qty`) ÷ SUM(`store_replenishment_lines.requested_qty`) across 332 replenishment lines. Target threshold ≥ 99.0%.
- **Fleet Route Utilization** = COUNT(DISTINCT `route_stops.stop_id`) ÷ COUNT(DISTINCT `delivery_routes.route_id`) across 8 stops over 3 delivery routes and 4 fleet vehicles.

## Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `RECEIVED` | Inbound supplier shipment accepted at DC dock. | Yes |
| `STORED` | Putaway completed into destination DC bin. | Yes |
| `RELEASED` | Pick wave generated and tasks assigned. | No |
| `PICKED` | Pick task staged for store containerization. | Yes |
| `DISPATCHED` | Shipment transferred to fleet carrier for line-haul route. | Yes |

## Reporting Caveats

- Operating window spans 2026-08-01 through 2026-08-27 across 27 daily partitions in `dc_daily_throughput`.
- All 332 store replenishment orders align 1:1 with `pick_tasks`, `shipments_to_stores`, and `shipment_lines`.
- Fleet operations service 26 stores using 3 fixed routes (`delivery_routes`) and 8 verified stops (`route_stops`) with 4 fleet vehicles (`fleet_vehicles`).
- DC inventory is strictly tracked across 40 distinct stocked products (`dc_inventory`).