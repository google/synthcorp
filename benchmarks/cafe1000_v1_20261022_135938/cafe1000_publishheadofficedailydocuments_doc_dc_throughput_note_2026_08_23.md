# DC Daily Throughput Operational Reference — 2026-08-23 16:00:00

Throughput metrics for 1 distribution centre (`dc_locations`), 6 `dc_zones`, 120 `dc_bins`, and 40 stocked products (`dc_inventory`) from 2026-08-01 through 2026-08-23 16:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical delivery logged in `dc_receipts` (62 rows) and `dc_receipt_lines` (62 rows). |
| Putaway | Bin placement movement in `dc_putaways` (62 rows) assigning items into `dc_bins`. |
| Pick Wave | Grouped replenishment batch in `pick_waves` (23 rows) driving `pick_tasks` (279 rows). |
| Replenishment Dispatch | Outbound delivery in `shipments_to_stores` (279 rows) fulfilling `store_replenishment_orders` (279 rows). |

## 2. Bespoke Metrics & Thresholds

- **Putaway Completion Ratio** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`). Target is 1.00 (currently 62 ÷ 62 across all 6 `dc_zones`).
- **Wave Task Execution Rate** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`pick_waves.wave_id`). Benchmark is 12.13 tasks/wave (279 tasks across 23 waves).
- **Line Fill Fulfillment Ratio** = COUNT(`shipment_lines.line_id`) ÷ COUNT(`store_replenishment_lines.line_id`). Baseline target 1.00 (279 shipment lines for 279 order lines).
- **Bin Saturation Rate** = COUNT(DISTINCT `dc_inventory.product_id`) ÷ COUNT(`dc_bins.bin_id`). Target ≤ 0.50 (40 distinct products in 120 bins = 0.33).

## 3. Status Encodings

| Stored value | Meaning | Counts toward active throughput |
| --- | --- | --- |
| `COMPLETED` | Finalized putaway, pick task, or outbound store delivery. | Yes |
| `STAGED` | Pick task packed and positioned at loading bay for route departure. | Yes |
| `RELEASED` | Pick wave generated and pending warehouse operative pick execution. | No |
| `CANCELLED` | Replenishment order line or dispatch revoked prior to loading. | No |

## 4. Reporting Caveats

- `dc_daily_throughput` contains 23 daily snapshots (2026-08-01 to 2026-08-23), corresponding to exactly 23 `pick_waves`.
- Supplier `purchase_orders` ended activity on 2026-08-18 (34 POs, $10,643.05 gross), but internal warehouse processing continued through 2026-08-23.
- All store replenishment dispatches route to 26 `stores` across 3 `delivery_routes`, 8 `route_stops`, and 4 `fleet_vehicles`.
- Non-racked inventory adjustments bypass `dc_putaways` and resolve directly in `fct_inventory_movements` (2,676 records).