# DC Daily Throughput Reference (2026-08-02 16:00:00)

Operational throughput metrics for 1 distribution centre (`dc_locations`), 6 storage zones (`dc_zones`), and 120 bins (`dc_bins`) covering 2026-08-01 through 2026-08-02 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Supplier inbound delivery logged in `dc_receipts` (6 records, 6 lines in `dc_receipt_lines`). |
| Putaway | Staged inventory moved to rack bins via `dc_putaways` (6 completed movements). |
| Pick Wave | Batch allocation in `pick_waves` (2 waves executed across 25 `pick_tasks`). |
| Store Replenishment | Order demand in `store_replenishment_orders` (25 orders, 25 lines in `store_replenishment_lines`). |
| Route Dispatch | Transit run in `delivery_routes` servicing 8 `route_stops` across 4 `fleet_vehicles`. |

## Metrics

- **Putaway Completion Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`); threshold is 1.0 (currently 6 ÷ 6 = 1.00).
- **Replenishment Fulfillment Ratio** = COUNT(`shipments_to_stores.shipment_id`) ÷ COUNT(`store_replenishment_orders.order_id`); must equal 1.00 (25 ÷ 25).
- **Wave Task Density** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`pick_waves.wave_id`); baseline is 12.5 tasks/wave (25 tasks ÷ 2 waves).
- **Fleet Route Utilization** = COUNT(`delivery_routes.route_id`) ÷ COUNT(`fleet_vehicles.vehicle_id`); threshold ≤ 1.0 (3 routes ÷ 4 fleet vehicles = 0.75).

## Operational Stage Encodings

| Stored Stage Entity | Count | Operational Meaning | Counts in Daily Throughput |
| --- | --- | --- | --- |
| `dc_receipts` | 6 | Inbound dock deliveries accepted | Yes |
| `dc_putaways` | 6 | Stock placed into active storage bins | Yes |
| `pick_waves` | 2 | Released batch picking waves | Yes |
| `shipments_to_stores` | 25 | Outbound staging dispatches to retail stores | Yes |
| `wholesale_shipments` | 16 | Outbound wholesale orders dispatched | Yes |
| `subscription_shipments`| 86 | Direct-to-consumer recurring parcel handoffs | Yes |

## Reporting Caveats

- Outbound parcel handoff tracking via `shipment_tracking_events` records 86 events between 2026-08-01 13:00:00 and 2026-08-02 06:00:00.
- Summary analytics rely on `dc_daily_throughput` containing exactly 2 historical snapshots for the active window.
- Store replenishment ran 1 line per order (25 `store_replenishment_orders` mapping 1:1 to 25 `store_replenishment_lines`).
- Line-haul distribution routes only cover 8 `route_stops` among the 20 registered company `stores`.