# Head Office DC Daily Throughput Reference (2026-08-18 16:00:00)

Operational reference for DC throughput across 1 DC location, 6 DC zones, 120 DC bins, and 4 fleet vehicles through 2026-08-18 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound delivery record in `dc_receipts` (48 rows, 48 lines across 6 suppliers). |
| Putaway | Stored warehouse placement logged in `dc_putaways` (48 records). |
| Pick Wave | Batch picking grouping in `pick_waves` (18 waves, 2026-08-01 to 2026-08-18). |
| Store Replenishment | Store-level reorder recorded in `store_replenishment_orders` (218 orders, 218 lines). |
| Scheduled Route | Outbound transit loop defined in `delivery_routes` (3 routes, 8 route stops). |

## Throughput Formulas and Targets

- **Putaway Completion Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`); threshold is 1.0 (currently 48 putaways for 48 receipt lines).
- **Pick Task Execution Rate** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`store_replenishment_lines.line_id`); evaluated per wave across 218 tasks.
- **Replenishment Dispatch Rate** = COUNT(`shipments_to_stores.shipment_id`) ÷ COUNT(`store_replenishment_orders.order_id`); perfectly matched at 218 shipments across 26 stores.
- **Route Utilization** = COUNT(`route_stops.stop_id`) ÷ COUNT(`delivery_routes.route_id`); baseline target is 2.67 stops per route (8 stops across 3 delivery routes).

## Operational Encodings

| Stored value | Meaning | Included in throughput |
| --- | --- | --- |
| `INBOUND_RECV` | Supplier stock received in `dc_receipts` (48 records). | Yes |
| `BIN_PUTAWAY` | Stock transferred to `dc_bins` via `dc_putaways` (48 records). | Yes |
| `WAVE_PICKED` | Order lines picked via `pick_tasks` across 18 `pick_waves`. | Yes |
| `STORE_DISPATCH` | Outbound delivery loaded into `shipments_to_stores` (218 lines). | Yes |

## Reporting Caveats

- Operational tracking in `dc_daily_throughput` covers 18 daily records spanning 2026-08-01 to 2026-08-18 16:00:00.
- Exactly 4 fleet vehicles handle transit across the 3 scheduled delivery routes and 8 route stops.
- Active warehouse SKU catalog is limited to 40 items in `dc_inventory` and `products`.
- Outbound fulfillment covers 218 total store shipments and 218 shipment lines without backlog.