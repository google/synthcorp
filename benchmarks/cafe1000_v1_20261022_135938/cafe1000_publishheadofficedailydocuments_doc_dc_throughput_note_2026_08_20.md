# DC Daily Throughput Reference Note — 2026-08-20 16:00:00

Throughput tracking covering 1 distribution center (`dc_locations`), 6 zones (`dc_zones`), 120 storage bins (`dc_bins`), and 40 stocked items (`dc_inventory`) from 2026-08-01 to 2026-08-20 16:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Putaway | Placement of received goods into `dc_bins` via `dc_putaways` (54 logged rows). |
| Pick Wave | Batched order fulfillment release tracked in `pick_waves` (20 completed runs). |
| Replenishment Order | Store-level stock request recorded in `store_replenishment_orders` (241 orders, 241 lines). |
| Route Stop | Designated drop-off location on an outbound schedule (`route_stops`, 8 stops across 3 routes). |

## 2. Metric Formulas and Operational Thresholds

- **Receipt Processing Rate** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipt_lines.id`); current baseline is 100% (54 putaways for 54 receipt lines).
- **Wave Task Allocation** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); currently averages 12.05 tasks per wave (241 tasks across 20 waves).
- **Fleet Route Coverage** = COUNT(`route_stops.id`) ÷ COUNT(`delivery_routes.id`); fixed ratio of 2.67 stops per route across 4 available `fleet_vehicles`.
- **Order Dispatch Ratio** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); strictly 1.0 (241 outbound shipments matching 241 store orders).

## 3. Status Encodings

| Stored Value | Meaning | Counts in Throughput |
| --- | --- | --- |
| `COMPLETED` | Pick task or wave run fully picked and packed into dispatch cages | Yes |
| `DISPATCHED` | Shipment transferred to carrier or vehicle (`shipments_to_stores`) | Yes |
| `STORED` | Putaway confirmed in assigned DC bin (`dc_putaways`) | Yes |
| `STAGED` | Received inventory waiting at dock; putaway pending | No |

## 4. Reporting Caveats

- `dc_daily_throughput` captures exactly 20 daily summaries between 2026-08-01 and 2026-08-20.
- All 241 `store_replenishment_lines` map 1:1 to single-line orders, pick tasks, and store shipments.
- Outbound fleet handoffs operate exclusively over 3 routes (`delivery_routes`) utilizing 4 dedicated fleet units (`fleet_vehicles`).
- Inbound supplier purchases for raw DC stock reconcile via 34 purchase orders and 54 DC receipts; exclude direct-to-store deliveries (320 `goods_receipts`).