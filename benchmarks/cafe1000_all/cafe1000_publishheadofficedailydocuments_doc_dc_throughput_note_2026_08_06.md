# Head Office Distribution Centre Daily Throughput Reference (2026-08-06 16:00:00)

Operational status across 1 DC location (`dc_locations`), 6 zones (`dc_zones`), and 120 storage bins (`dc_bins`) for the period 2026-08-01 through 2026-08-06.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Physical delivery logged in `dc_receipts` (19 rows) and itemized in `dc_receipt_lines` (19 rows). |
| Putaway | Confirmed relocation of staged receipt lines into designated DC bins (`dc_putaways`: 19 rows). |
| Pick Wave | Grouped batch run for fulfilling store replenishment demand (`pick_waves`: 6 rows). |
| Replenishment Order | Store-generated inventory request recorded in `store_replenishment_orders` (73 rows). |
| Outbound Dispatch | Store shipment handoff recorded in `shipments_to_stores` (73 rows) across 3 `delivery_routes`. |

## 2. Bespoke Metrics & Operational Formulas

- **Putaway Execution Rate** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipt_lines.id`). Baseline requirement is 1.00 (currently 19 / 19).
- **Wave Picking Completion Ratio** = COUNT(`pick_tasks.id`) completed ÷ COUNT(`store_replenishment_lines.id`). Current volume: 73 tasks across 6 waves.
- **Line-Haul Dispatch Adherence** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`). Current state is 73 / 73 dispatched across 4 `fleet_vehicles` and 8 `route_stops`.
- **Wholesale Order Fulfillment Rate** = COUNT(`wholesale_shipments.id`) ÷ COUNT(`wholesale_orders.id`). Evaluates to 56 / 56 ($16,800.00 gross value).

## 3. Workflow & Status Encodings

| Stored value | Meaning | Counts as Completed Throughput |
| --- | --- | --- |
| `dc_receipts` (19) | Supplier PO line arrival confirmed at loading dock | Yes |
| `dc_putaways` (19) | Unit moved from receiving bay to target bin | Yes |
| `pick_waves` (6) | Batched picking cycle released to DC floor | Yes |
| `shipments_to_stores` (73) | Order tendered to route fleet for delivery | Yes |
| `wholesale_shipments` (56) | Handoff to external wholesale line-haul | Yes |

## 4. Reporting Caveats

- `dc_daily_throughput` holds exactly 6 rollup rows representing snapshot dates 2026-08-01 through 2026-08-06.
- Cross-dock movements bypass `dc_putaways` storage bins directly into active `pick_waves`.
- Fleet delivery network is strictly bounded by 3 `delivery_routes`, 4 `fleet_vehicles`, and 8 `route_stops` serving 20 total `stores`.
- E-commerce parcel fulfillment is tracked separately in `subscription_shipments` (258 rows) and does not decrement `shipments_to_stores`.