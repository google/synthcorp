# Head Office DC Daily Throughput Reference (2026-08-26 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Supplier intake logged in `dc_receipts` (71 rows) and `dc_receipt_lines` (71 rows) for 1 DC location. |
| Putaway | Staged movement in `dc_putaways` (71 rows) storing inventory into 120 bins across 6 DC zones. |
| Pick Wave | Grouped replenishment batch in `pick_waves` (26 waves spanning 318 tasks in `pick_tasks`). |
| Store Replenishment | Resupply requests recorded in `store_replenishment_orders` (318 rows) and `store_replenishment_lines` (318 rows). |
| Outbound Dispatch | Store handoff logged in `shipments_to_stores` (318 rows) and `shipment_lines` (318 rows) over 3 delivery routes. |

## Metric Formulas and Thresholds

- **Putaway Completion Ratio** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipts.id`); current baseline is 1.0 (71 putaways for 71 receipts).
- **Pick Wave Task Density** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); yields 12.23 tasks per wave (318 tasks across 26 waves).
- **Replenishment Fulfillment Ratio** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); balanced at 1.0 (318 dispatches for 318 store orders).
- **Route Stop Allocation** = COUNT(`route_stops.id`) ÷ COUNT(`delivery_routes.id`); fixed network profile of 2.67 stops per route across 4 fleet vehicles.
- **Handoff Tracking Ratio** = COUNT(`shipment_tracking_events.id`) ÷ COUNT(`subscription_shipments.id`); 1:1 carrier handoff coverage (1,103 tracking events across 1,103 shipments).

## Reporting Caveats

- Outbound shipments to stores (`shipments_to_stores`, 318 rows) serve 26 total stores using 4 fleet vehicles across 3 routes and 8 route stops.
- Inbound receipts at the distribution centre (`dc_receipts`, 71 rows) must not be confused with retail goods receipts (`goods_receipts`, 416 rows).
- Outbound wholesale consignments (`wholesale_shipments`, 229 rows; `finished_goods_movements`, 229 rows) are tracked outside the store replenishment pipeline.
- `dc_daily_throughput` contains 26 daily records covering operations from 2026-08-01 through 2026-08-26 16:00:00.