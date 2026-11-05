# DC Throughput Reference — 2026-08-03 16:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inbound inventory delivery logged in `dc_receipts` with items detailed in `dc_receipt_lines`. |
| Putaway | Transfer of staged stock into designated `dc_bins`, tracked via `dc_putaways`. |
| Pick Wave | Batched order-picking window defined in `pick_waves`, grouping discrete `pick_tasks`. |
| Store Replenishment | Outlet stock order logged in `store_replenishment_orders` fulfilled by `shipments_to_stores`. |

## Metrics and Thresholds

- **Putaway Execution Rate** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipt_lines`); strictly 1.0 (10 putaways against 10 receipt lines).
- **Pick Wave Task Density** = COUNT(`pick_tasks`) ÷ COUNT(`pick_waves`); evaluates 37 pick tasks across 3 pick waves (12.33 tasks per wave).
- **Order Dispatch Ratio** = COUNT(`shipments_to_stores`) ÷ COUNT(`store_replenishment_orders`); 37 dispatched store shipments for 37 replenishment orders.
- **Route Stop Density** = COUNT(`route_stops`) ÷ COUNT(`delivery_routes`); 8 delivery stops configured across 3 delivery routes.

## Operational Entity Structure

| Entity Table | Stored Count | Operational Scope |
| --- | --- | --- |
| `dc_locations` | 1 | Primary central distribution centre. |
| `dc_zones` | 6 | Warehouse functional storage zones. |
| `dc_bins` | 120 | Distinct physical storage bins. |
| `dc_inventory` | 40 | Actively tracked item inventory records. |
| `fleet_vehicles` | 4 | Fleet units servicing outbound transport routes. |

## Reporting Caveats

- `dc_daily_throughput` captures 3 daily ledger records spanning 2026-08-01 through 2026-08-03 at 16:00:00.
- All 37 `pick_tasks` map exactly 1:1 to 37 `shipment_lines` and 37 `shipments_to_stores`.
- Inbound receiving exhibits zero backlog: `dc_receipts`, `dc_receipt_lines`, and `dc_putaways` all record exactly 10 rows.
- Line-haul store delivery is distributed across 3 `delivery_routes` servicing 8 `route_stops` using 4 `fleet_vehicles`.