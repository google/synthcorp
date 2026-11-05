# Head Office DC Daily Throughput Note — 2026-08-24 16:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound delivery record logged in `dc_receipts` (64 rows, 64 associated `dc_receipt_lines`). |
| DC Putaway | Inventory placement transaction logged in `dc_putaways` (64 rows) transferring received stock into `dc_bins`. |
| Pick Wave | Grouped picking run logged in `pick_waves` (24 waves from 2026-08-01 to 2026-08-24). |
| Store Replenishment | Stock request order stored in `store_replenishment_orders` (293 rows, 293 `store_replenishment_lines`). |
| Store Dispatch | Completed store transfer logged in `shipments_to_stores` (293 rows, 293 `shipment_lines`). |

## 2. Bespoke Metric Formulas and Thresholds

- **Receipt Putaway Completion Ratio** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipts.id`); reads `dc_putaways` and `dc_receipts`, currently 1.0 (64 putaways for 64 receipts).
- **Pick Wave Workload Density** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); reads `pick_tasks` and `pick_waves`, averaging 12.21 tasks per wave (293 tasks across 24 waves).
- **Store Replenishment Dispatch Rate** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); reads `shipments_to_stores` and `store_replenishment_orders`, currently 1.0 (293 shipments against 293 orders).
- **Route Stop Coverage** = COUNT(`route_stops.id`) ÷ COUNT(`delivery_routes.id`); reads `route_stops` and `delivery_routes`, tracking 8 stops across 3 delivery routes assigned to 4 fleet vehicles.

## 3. Reporting Caveats

- Operating window spans 2026-08-01 through 2026-08-24 at 16:00:00, represented by 24 daily records in `dc_daily_throughput`.
- Replenishment pipelines maintain strict 1:1 entity counts: exactly 293 `store_replenishment_orders`, 293 `store_replenishment_lines`, 293 `pick_tasks`, 293 `shipments_to_stores`, and 293 `shipment_lines`.
- DC physical storage consists of 1 location (`dc_locations`), 6 zones (`dc_zones`), 120 bins (`dc_bins`), and holds 40 tracked inventory items (`dc_inventory`).
- Outbound wholesale handoffs (`wholesale_shipments`, 219 rows) are tracked independently from retail store replenishment dispatches (`shipments_to_stores`, 293 rows).