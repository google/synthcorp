# Head Office DC Daily Throughput Reference

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound dock shipment logged in `dc_receipts`; detailed in `dc_receipt_lines`. |
| Putaway | Storage transfer from staging into bins, tracked in `dc_putaways`. |
| Pick Wave | Consolidated picking window grouping scheduled tasks in `pick_waves`. |
| Replenishment Shipment | Store fulfillment delivery recorded in `shipments_to_stores` with items in `shipment_lines`. |

## Metric Formulas and Thresholds

- **Putaway Execution Rate** = COUNT(`dc_putaways.id`) / COUNT(`dc_receipts.id`). Baseline is 1.0 (33 putaways completed against 33 inbound receipts).
- **Pick Wave Density** = COUNT(`pick_tasks.id`) / COUNT(`pick_waves.id`). Baseline is 12.33 tasks per wave (148 pick tasks across 12 pick waves).
- **Store Order Dispatched Ratio** = COUNT(`shipments_to_stores.id`) / COUNT(`store_replenishment_orders.id`). Target is 1.0 (148 dispatches for 148 orders).
- **Route Stop Density** = COUNT(`route_stops.id`) / COUNT(`delivery_routes.id`). Target network average is 2.67 stops per route (8 stops across 3 delivery routes).

## Reporting Caveats

- `dc_daily_throughput` covers 12 report records spanning 2026-08-01 through 2026-08-12 for 1 central distribution center (`dc_locations` = 1).
- Warehouse layout is bounded by 6 staging zones (`dc_zones`), 120 storage bins (`dc_bins`), and 40 active stock SKUs (`dc_inventory`).
- Outbound replenishment fleet is constrained to 4 dedicated transport vehicles (`fleet_vehicles`) serving 20 company and franchise stores (`stores`).
- Inbound receipts in `dc_receipts` (33 rows) operate independently from accounting purchase orders in `purchase_orders` (28 rows) and goods receipts in `goods_receipts` (192 rows).