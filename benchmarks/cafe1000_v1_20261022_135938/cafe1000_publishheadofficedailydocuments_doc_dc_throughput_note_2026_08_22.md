# DC Daily Throughput Operational Reference — 2026-08-22 16:00:00

Operational baseline covering the distribution centre network (1 `dc_locations`, 6 `dc_zones`, 120 `dc_bins`, 40 `dc_inventory` records) across 2026-08-01 through 2026-08-22.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical pallet delivery recorded in `dc_receipts` and detailed in `dc_receipt_lines`. |
| Putaway Movement | Bin replenishment event in `dc_putaways` transferring stock into assigned storage in `dc_bins`. |
| Pick Wave | Operational batch in `pick_waves` aggregating store orders into scheduled fulfillment windows. |
| Store Replenishment | Order demand row in `store_replenishment_orders` fulfilled by dispatch via `shipments_to_stores`. |

## 2. Metric Formulas and Thresholds

- **Putaway Completion Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`). Target is 1.00; requires exact parity against verified supplier receipts.
- **Wave Fulfillment Ratio** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`store_replenishment_lines.line_id`). Target is 1.00; measures line completion across active waves.
- **Average Route Stop Density** = COUNT(`route_stops.stop_id`) ÷ COUNT(`delivery_routes.route_id`). Fixed threshold baseline is 2.67 stops across scheduled paths.
- **Fleet Allocation Efficiency** = Dispatched vehicles ÷ COUNT(`fleet_vehicles.vehicle_id`). Maximum distribution capacity is capped at 4 vehicles.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Throughput |
| --- | --- | --- |
| `COMPLETED` | Pick task or putaway confirmed in designated DC bin. | Yes |
| `DISPATCHED` | Shipment transferred to carrier on an active delivery route. | Yes |
| `STAGED` | Pick wave consolidated on dock staging floor, awaiting line-haul handoff. | No |
| `CANCELLED` | Order line voided prior to wave allocation or picking. | No |

## 4. Reporting Caveats

- `dc_daily_throughput` contains 22 chronological daily records spanning 2026-08-01 through 2026-08-22.
- Cumulative supplier receiving maintains strict parity at 60 `dc_receipts`, 60 `dc_receipt_lines`, and 60 `dc_putaways`.
- Replenishment pipeline totals exactly 265 `store_replenishment_orders`, 265 `pick_tasks`, 265 `shipments_to_stores`, and 265 `shipment_lines` across 22 `pick_waves`.
- Outbound logistics routing is confined to 3 `delivery_routes`, 8 `route_stops`, and 4 `fleet_vehicles`.