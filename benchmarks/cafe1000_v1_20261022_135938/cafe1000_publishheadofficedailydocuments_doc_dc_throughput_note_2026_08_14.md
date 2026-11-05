# Distribution Centre Daily Throughput Reference (2026-08-14 16:00:00)

## 1. DC Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inward supplier delivery recorded in `dc_receipts` (39 records across 1 `dc_locations` record). |
| Putaway Movement | Stock bin stowage in `dc_putaways` allocated to 120 `dc_bins` across 6 `dc_zones`. |
| Pick Wave | Batched order allocation in `pick_waves` (14 runs, 2026-08-01 to 2026-08-14) executing 169 `pick_tasks`. |
| Store Replenishment | Store-facing outbound fulfillment logged in `shipments_to_stores` (169 dispatches across 3 `delivery_routes`). |

## 2. Bespoke Metric Formulas

- **Putaway Execution Ratio** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipts`); exactly 1.0 (39 completed putaways to 39 inbound receipts).
- **Pick Task Coverage** = COUNT(`pick_tasks`) ÷ COUNT(`store_replenishment_lines`); exactly 1.0 (169 tasks executing 169 order lines).
- **Shipment Manifest Match** = COUNT(`shipment_lines`) ÷ COUNT(`shipments_to_stores`); 1.0 across 169 store shipments.
- **Stop-to-Route Density** = COUNT(`route_stops`) ÷ COUNT(`delivery_routes`); 8 stops apportioned over 3 delivery routes utilizing 4 `fleet_vehicles`.

## 3. Operational Caveats

- Daily throughput reporting (`dc_daily_throughput`) contains 14 sequential records spanning 2026-08-01 through 2026-08-14.
- Outbound wholesale dispatches mirror warehouse activity but post separately: 133 `wholesale_orders` produced 133 `wholesale_shipments` and 133 `finished_goods_movements`.
- The network serves 20 operational `stores`, but dedicated DC replenishment logistics route strictly through 8 `route_stops`.
- DC on-hand inventory is restricted to 40 managed SKU positions (`dc_inventory`) across 6 designated storage zones (`dc_zones`).