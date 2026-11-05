# DC Daily Throughput Operational Reference

Operational benchmark as of 2026-08-15 16:00:00 covering 1 distribution centre (`dc_locations`), 6 zones (`dc_zones`), and 120 storage bins (`dc_bins`) servicing 26 stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical delivery verified into `dc_receipts` and `dc_receipt_lines`. |
| Putaway Movement | Transfer of received stock from staging into designated `dc_bins`. |
| Pick Wave | Batched release (`pick_waves`) consolidating replenishment demands. |
| Store Replenishment | Outbound order dispatched via dedicated `fleet_vehicles` across defined `delivery_routes`. |

## 2. Bespoke Metrics and Thresholds

- **Putaway Execution Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`). Threshold: 1.00; operating at 41 putaways across 41 receipt lines.
- **Wave Fulfillment Ratio** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`store_replenishment_lines.line_id`). Ratio = 1.00 (179 tasks executed for 179 order lines across 15 pick waves).
- **Replenishment Dispatch Completion** = COUNT(`shipments_to_stores.shipment_id`) ÷ COUNT(`store_replenishment_orders.order_id`). Target: 1.00; 179 shipments dispatched for 179 orders.
- **Vehicle Route Allocation** = COUNT(`route_stops.stop_id`) ÷ COUNT(`delivery_routes.route_id`). Baseline: 2.67 (8 stops distributed across 3 routes using 4 fleet vehicles).

## 3. Throughput Execution Status Encodings

| Stored value | Meaning | Counts as throughput |
| --- | --- | --- |
| `RECEIPT_STAGED` | Inbound items accepted into dock staging (`dc_receipts`). 41 records. | Yes |
| `PUTAWAY_COMP` | Inventory assigned to active bin allocation (`dc_putaways`). 41 records. | Yes |
| `WAVE_CLOSED` | Consolidation cycle completed across 15 `pick_waves`. 15 records. | Yes |
| `STORE_DISPATCH` | Outbound custody transferred to route drivers (`shipments_to_stores`). 179 records. | Yes |

## 4. Reporting Caveats

- `dc_daily_throughput` holds exactly 15 daily snapshots covering 2026-08-01 through 2026-08-15 without pipeline gaps.
- Active warehouse inventory counts exactly 40 SKUs (`dc_inventory` = 40 rows) matched to master catalog products.
- Store deliveries are constrained to 3 defined `delivery_routes` servicing 8 `route_stops` via 4 `fleet_vehicles`.
- DC purchase receipt rows (41 `dc_receipts`) reflect warehouse docking, separate from system-wide store-level goods receipts (240 `goods_receipts`).