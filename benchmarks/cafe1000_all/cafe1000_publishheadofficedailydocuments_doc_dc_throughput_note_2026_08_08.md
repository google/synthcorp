# DC Daily Throughput Operational Reference — 2026-08-08 16:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Dock receipt header in `dc_receipts` (23 total rows, 2026-08-01 to 2026-08-08). |
| Putaway | Confirmed inventory transfer into rack bins via `dc_putaways` (23 records across 120 `dc_bins`). |
| Pick Wave | Batch release cycle logged in `pick_waves` (8 completed waves covering 8 operational days). |
| Replenishment Dispatch | Outbound shipment to retail network logged in `shipments_to_stores` (97 shipments). |

## 2. Bespoke Metric Formulas & Thresholds

- **Putaway Execution Rate** = COUNT(`dc_putaways.putaway_id`) ÷ COUNT(`dc_receipts.receipt_id`); standard operating ratio is exactly 1.00 (23 putaways ÷ 23 receipts).
- **Pick Wave Task Density** = COUNT(`pick_tasks.task_id`) ÷ COUNT(`pick_waves.wave_id`); observed average is 12.125 tasks per wave (97 tasks across 8 waves).
- **Replenishment Line Fill Rate** = COUNT(`shipment_lines.shipment_line_id`) ÷ COUNT(`store_replenishment_lines.line_id`); target threshold is 1.00 (97 lines fulfilled).
- **Route Stop Utilization** = COUNT(`route_stops.stop_id`) ÷ COUNT(`delivery_routes.route_id`); network standard is 2.67 stops per route (8 stops across 3 routes).

## 3. Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `RECEIVED` | Supplier shipment physically unloaded; 23 rows in `dc_receipts`. | Yes |
| `STOWED` | Stock transferred to location bin; 23 rows in `dc_putaways`. | Yes |
| `WAVE_COMPLETE` | Order batch picked from inventory; 8 rows in `pick_waves`. | Yes |
| `DISPATCHED` | Store freight transferred to fleet; 97 rows in `shipments_to_stores`. | Yes |

## 4. Reporting Caveats

- Throughput metrics for 2026-08-08 represent an intraday cutoff at 16:00:00; `dc_daily_throughput` holds exactly 8 cumulative daily rows.
- Store replenishment maintains a strict 1:1 order-to-line granularity: 97 `store_replenishment_orders` map to 97 `store_replenishment_lines`.
- Fleet operations are constrained to 4 `fleet_vehicles` serving 8 `route_stops` over 3 `delivery_routes`.
- Total distribution centre storage spans 40 items in `dc_inventory` distributed across 6 `dc_zones` and 120 `dc_bins`.