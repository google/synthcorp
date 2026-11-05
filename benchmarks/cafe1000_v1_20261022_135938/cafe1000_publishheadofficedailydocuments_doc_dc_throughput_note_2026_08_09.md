# DC Daily Throughput Reference — 2026-08-09 16:00:00

Throughput ledger across 1 location (`dc_locations`), 6 zones (`dc_zones`), and 120 storage bins (`dc_bins`) for the period 2026-08-01 through 2026-08-09 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Dock delivery logged in `dc_receipts` (26 rows) matching `dc_receipt_lines` (26 rows). |
| Putaway | Movement record in `dc_putaways` (26 rows) transferring received lots into target bin locations. |
| Pick Wave | Grouped batch in `pick_waves` (9 rows) generating operational work in `pick_tasks` (110 rows). |
| Store Dispatch | Outbound shipment record in `shipments_to_stores` (110 rows) fulfilling `store_replenishment_orders`. |

## Throughput Metrics & Rules

- **Putaway completion rate** = `COUNT(dc_putaways.putaway_id)` ÷ `COUNT(dc_receipt_lines.line_id)`. Threshold is 1.00; operating at 26 ÷ 26 across 6 `dc_zones`.
- **Wave pick density** = `COUNT(pick_tasks.task_id)` ÷ `COUNT(pick_waves.wave_id)`. Operational density is 12.22 tasks/wave (110 tasks across 9 waves).
- **Replenishment order fill rate** = `COUNT(shipments_to_stores.shipment_id)` ÷ `COUNT(store_replenishment_orders.order_id)`. Current benchmark is 1.00 (110 dispatches for 110 orders).
- **Stop density per route** = `COUNT(route_stops.stop_id)` ÷ `COUNT(delivery_routes.route_id)`. Fixed at 2.67 (8 stops across 3 scheduled routes utilizing 4 `fleet_vehicles`).

## Status Encodings

| Stored value | Meaning | Counts toward active throughput |
| --- | --- | --- |
| `RECEIVED` | Supplier delivery logged at DC dock via `dc_receipts`. | Yes |
| `PUTAWAY` | Stock confirmed in bin via `dc_putaways`. | Yes |
| `WAVED` | Released to DC floor via `pick_waves` and `pick_tasks`. | Yes |
| `DISPATCHED` | Transferred to carrier via `shipments_to_stores`. | Yes |

## Operational Reporting Caveats

- `dc_daily_throughput` holds exactly 9 summary rows spanning 2026-08-01 to 2026-08-09; it excludes non-DC direct supplier deliveries logged in `goods_receipts` (144 rows).
- Inbound DC receipts map against 22 purchase orders ($6,659.75 gross) created 2026-08-01 through 2026-08-04 across 6 suppliers.
- Outbound replenishment exactly balances at 110 orders, 110 replenishment lines, and 110 store shipments across 20 active stores.
- Line-haul and store dispatches are limited to 4 fleet vehicles across 3 delivery routes; unassigned routes log zero movements.