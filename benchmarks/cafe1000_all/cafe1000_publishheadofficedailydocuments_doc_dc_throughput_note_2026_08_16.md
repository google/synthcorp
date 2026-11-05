# Distribution Centre Throughput Reference — 2026-08-16

Operational state across 1 DC location, 6 zones, 120 bins, and 4 fleet vehicles: 44 DC receipts, 44 putaways, 16 pick waves, 193 pick tasks, and 193 store replenishment shipments logged from 2026-08-01 to 2026-08-16 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Single entry in `dc_receipts` (44 records) matching 44 `dc_receipt_lines`. |
| Putaway Task | Stock transfer in `dc_putaways` (44 records) from receiving docks to `dc_bins`. |
| Pick Wave | Operational wave batch in `pick_waves` (16 waves across 16 calendar days). |
| Replenishment Order | Store order in `store_replenishment_orders` (193 orders across 26 stores). |
| Scheduled Route | Outbound dispatch lane in `delivery_routes` (3 routes across 8 route stops). |

## Metric Formulas and Thresholds

- **Putaway Completion Rate** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipts.id`); operational baseline is 1.00 (44 putaways ÷ 44 receipts).
- **Wave Task Density** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); yields 12.06 tasks per wave across 193 tasks and 16 waves.
- **Replenishment Dispatch Ratio** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); balanced at 1.00 (193 shipments ÷ 193 orders).
- **Route Stop Density** = COUNT(`route_stops.id`) ÷ COUNT(`delivery_routes.id`); fixed network average of 2.67 stops per route (8 stops across 3 routes).

## Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `COMPLETED` | Pick wave, putaway movement, or wave task finalized. | Yes |
| `DISPATCHED` | Shipment transferred to fleet carrier for delivery. | Yes |
| `STAGED` | Picked goods assembled in DC staging zone awaiting vehicle load. | No |
| `HOLD` | Inventory flagged in `dc_inventory`; unavailable for allocation. | No |

## Reporting Caveats

- `dc_daily_throughput` tracks 16 summary rows from 2026-08-01 through 2026-08-16; intra-day data cuts off at 16:00:00.
- Every store order consists of exactly one item line (`store_replenishment_orders` = 193, `store_replenishment_lines` = 193).
- Fleet dispatches utilize 4 `fleet_vehicles` over 3 `delivery_routes`; surplus capacity covers route maintenance.
- Outbound wholesale freight (149 records in `wholesale_shipments`) bypasses store replenishment routes and must be queried separately.