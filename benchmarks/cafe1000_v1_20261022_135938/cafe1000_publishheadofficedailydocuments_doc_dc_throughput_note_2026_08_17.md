# Distribution Centre Daily Throughput Reference — 2026-08-17

Operational state for Head Office DC through 2026-08-17 16:00:00 across 1 DC location, 6 zones, 120 bins, and 26 stores.

## 1. DC Terminology

| Term | Definition |
| --- | --- |
| `dc_receipts` | Inbound supplier shipment intake records; 46 header rows logged. |
| `dc_putaways` | Directed putaway tasks from staging to bins; 46 verified records. |
| `pick_waves` | Batch wave release groups; 17 waves between 2026-08-01 and 2026-08-17. |
| `store_replenishment_orders` | Outbound inventory requests from store network; 207 orders total. |
| `shipments_to_stores` | Manifested shipments dispatched to routes; 207 consignments completed. |

## 2. Metrics & Operational Formulas

- **Putaway Execution Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.receipt_line_id`). Target 1.00; operating at 46 ÷ 46 (100%).
- **Pick Wave Density** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`pick_waves.wave_id`). Average 12.18 lines/wave across 207 tasks and 17 waves.
- **Replenishment Fulfillment Ratio** = COUNT(`shipments_to_stores.shipment_id`) ÷ COUNT(`store_replenishment_orders.order_id`). Target 1.00; exactly 207 ÷ 207.
- **Stop Coverage per Route** = COUNT(`route_stops.stop_id`) ÷ COUNT(`delivery_routes.route_id`). Density equals 8 stops across 3 delivery routes (2.67 stops/route).

## 3. Storage & Fleet Structure

| Entity / Code | Count | Operational Definition | Active Status |
| --- | --- | --- | --- |
| `dc_locations` | 1 | Head Office primary distribution centre facility | Active |
| `dc_zones` | 6 | Warehouse functional storage zones | Active |
| `dc_bins` | 120 | Pick and reserve storage bin locations | Active |
| `fleet_vehicles` | 4 | Dedicated transport vehicles for line-haul dispatch | Active |
| `delivery_routes` | 3 | Scheduled replenishment dispatch corridors | Active |

## 4. Operational Reporting Caveats

- Operating window snapshot closes at 2026-08-17 16:00:00; activity occurring after 16:00 posts to the 2026-08-18 throughput day.
- Table `dc_daily_throughput` contains 17 daily rows spanning 2026-08-01 through 2026-08-17.
- Fleet delivery routes (`delivery_routes`) track 8 scheduled stops, while store replenishment orders service all 26 properties.
- Purchase orders (`purchase_orders`, 28 records, $9,147.65) span 2026-08-01 to 2026-08-11; subsequent receipts clear against scheduled standing orders.