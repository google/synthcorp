# DC Daily Throughput & Replenishment Reference

Distribution center operations as of 2026-08-25 16:00:00 covering 1 DC location, 6 DC zones, 120 DC bins, 4 fleet vehicles, and 25 daily throughput reporting cycles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound delivery recorded in `dc_receipts`; maps 1:1 to `dc_receipt_lines` (67 rows). |
| Putaway | Confirmed bin placement recorded in `dc_putaways` (67 rows). |
| Pick Wave | Batched order fulfillment cycle in `pick_waves` (25 rows, 2026-08-01 to 2026-08-25). |
| Replenishment Shipment | Store dispatch record in `shipments_to_stores` (305 rows across 305 shipment lines). |

## 2. Bespoke Metric Formulas

- **Putaway Execution Rate** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipts.id`); target is 1.00 (currently 67 ÷ 67 = 1.00).
- **Pick Wave Task Density** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); reads `pick_tasks` (305 rows) and `pick_waves` (25 rows), averaging 12.20 tasks per wave.
- **Store Shipment Fulfillment Ratio** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); reads 305 shipments against 305 replenishment orders (1.00 ratio).
- **Route Stop Density** = COUNT(`route_stops.id`) ÷ COUNT(`delivery_routes.id`); reads `route_stops` (8 rows) across `delivery_routes` (3 rows), averaging 2.67 stops per route.

## 3. Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `STORED` | Receipt verified and placed into bin via `dc_putaways` (67 rows). | Yes |
| `COMPLETED` | Pick task executed and staged via `pick_tasks` (305 rows). | Yes |
| `DISPATCHED` | Shipment transferred to carrier route via `shipments_to_stores` (305 rows). | Yes |
| `CANCELLED` | Order voided prior to wave release in `store_replenishment_orders`. | No |

## 4. Reporting Caveats

- `dc_receipts`, `dc_receipt_lines`, and `dc_putaways` maintain strict 1:1 parity at 67 rows between 2026-08-01 and 2026-08-25.
- Store fulfillment metrics map 1:1 between `store_replenishment_orders` (305), `pick_tasks` (305), and `shipments_to_stores` (305).
- Fleet dispatch is constrained to 4 `fleet_vehicles` servicing 3 `delivery_routes` and 8 `route_stops` across 26 network `stores`.
- Historical warehouse activity in `dc_daily_throughput` spans exactly 25 reporting days from 2026-08-01 through 2026-08-25.