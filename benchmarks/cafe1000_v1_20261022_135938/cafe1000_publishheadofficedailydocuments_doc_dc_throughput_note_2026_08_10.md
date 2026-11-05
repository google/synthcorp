# DC Throughput Reference Note: 2026-08-10 16:00:00

Distribution centre operations cover 1 location (`dc_locations`), 6 zones (`dc_zones`), 120 bins (`dc_bins`), and 4 fleet vehicles (`fleet_vehicles`) serving 3 scheduled routes (`delivery_routes`) with 8 stops (`route_stops`) through 2026-08-10.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inbound line posted to `dc_receipts` and `dc_receipt_lines` (29 rows cumulative). |
| Putaway | Movement from DC staging bin to storage rack logged in `dc_putaways` (29 rows). |
| Pick Wave | Batched order fulfillment run in `pick_waves` (10 rows, 2026-08-01 to 2026-08-10). |
| Store Replenishment | Intersite order captured in `store_replenishment_orders` (124 rows across 20 stores). |
| Outbound Dispatch | Store freight manifests recorded in `shipments_to_stores` (124 rows). |

## 2. Bespoke Metric Formulas

- **Putaway Completion Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipt_lines.line_id`); threshold is 1.0 (currently 29 ÷ 29).
- **Pick Wave Task Density** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`pick_waves.wave_id`); reads 124 tasks across 10 waves (12.4 tasks/wave).
- **Route Dispatch Fill** = COUNT(`shipments_to_stores.shipment_id`) ÷ COUNT(`delivery_routes.route_id`); allocates 124 shipments over 3 routes.
- **Replenishment Line Variance** = COUNT(`shipment_lines.line_id`) − COUNT(`store_replenishment_lines.line_id`); target is 0 (exactly 124 vs 124 lines).

## 3. Status Encodings

| Stored value | Meaning | Counts toward active throughput |
| --- | --- | --- |
| `ZREL` | Released for picking or shipment staging. | Yes |
| `ACTIVE_L2` | Active picking wave or transit route in progress. | Yes |
| `COMPLETED` | Fully received, put away, or dispatched. | Yes |
| `HOLD` | Quality or stock hold; blocked from replenishment. | No |

## 4. Reporting Caveats

- `dc_daily_throughput` holds exactly 10 daily snapshot records (2026-08-01 through 2026-08-10); partial day metrics cut off at 16:00:00.
- All 124 `store_replenishment_orders` map 1:1 to `store_replenishment_lines` and `pick_tasks`; split picking is not enabled.
- Cross-dock movements bypass `dc_putaways` and must be evaluated directly via `goods_receipts` (160 rows).
- Outbound handoffs across 3 routes feed 8 active route stops; deliveries to remaining company stores use external wholesale carriers.