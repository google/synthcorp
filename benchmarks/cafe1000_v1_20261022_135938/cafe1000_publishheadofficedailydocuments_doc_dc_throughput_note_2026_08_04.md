# Head Office DC Daily Throughput Reference (2026-08-04 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical intake recorded in `dc_receipts` (13 rows) and itemized in `dc_receipt_lines` (13 rows). |
| Putaway | Relocation of received inventory into storage bins; tracked in `dc_putaways` (13 rows) across 120 `dc_bins`. |
| Pick Wave | Batched order grouping in `pick_waves` (4 rows, 2026-08-01 to 2026-08-04) generating `pick_tasks` (51 rows). |
| Store Shipment | Store replenishment freight logged in `shipments_to_stores` (51 rows) with `shipment_lines` (51 rows). |
| Route Delivery | Outbound vehicle dispatches across 3 `delivery_routes` servicing 8 `route_stops` via 4 `fleet_vehicles`. |

## Metrics and Formulas

- **Putaway Completion Ratio** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipt_lines.id`). Baseline is 1.00; resolves to 13 putaways against 13 receipt lines in 1 `dc_locations`.
- **Replenishment Fill Rate** = COUNT(`shipment_lines.id`) ÷ COUNT(`store_replenishment_lines.id`). Baseline is 1.00; resolves to 51 shipment lines against 51 replenishment lines.
- **Pick Execution Ratio** = COUNT(`pick_tasks.id`) ÷ COUNT(`store_replenishment_orders.id`). Baseline is 1.00; resolves to 51 pick tasks across 4 `pick_waves` for 51 replenishment orders.
- **Fleet Route Utilization** = COUNT(DISTINCT `delivery_routes.id`) ÷ COUNT(`fleet_vehicles.id`). Upper limit is 1.00; 3 routes active across 4 available fleet vehicles.

## Reporting Caveats

- Warehouse throughput aggregation in `dc_daily_throughput` covers 4 recorded days from 2026-08-01 through 2026-08-04.
- All 51 `store_replenishment_orders` map 1:1 to 51 `pick_tasks` and 51 `shipments_to_stores` across the 8 defined `route_stops`.
- Inventory balances represent 40 distinct items in `dc_inventory` partitioned across 6 `dc_zones` and 120 `dc_bins` within the single distribution centre.
- Carrier dispatches across the 3 `delivery_routes` distribute supplies across the active network of 20 `stores`.