# Head Office DC Daily Throughput Reference Note

Operational status as of 2026-08-19 16:00:00 covering 1 distribution center (`dc_locations`), 6 zones (`dc_zones`), and 120 bins (`dc_bins`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Putaway | Directed placement from dock receipts to storage bins (`dc_putaways`, 50 total). |
| Pick Wave | Batched order release cycle (`pick_waves`, 19 records across 2026-08-01 to 2026-08-19). |
| Store Replenishment | Reorder request from retail stores (`store_replenishment_orders`, 228 records). |
| Delivery Route | Dedicated dispatch run (`delivery_routes`, 3 routes mapped to 8 `route_stops`). |

## 2. Bespoke Metric Formulas & Thresholds

- **Putaway conversion rate** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipts`). Current baseline is 1.0 (50 putaways across 50 receipts).
- **Pick task density** = COUNT(`pick_tasks`) ÷ COUNT(`pick_waves`). Evaluates to exactly 12.0 tasks per wave (228 tasks across 19 waves).
- **Replenishment line ratio** = COUNT(`store_replenishment_lines`) ÷ COUNT(`store_replenishment_orders`). Fixed at 1.0 item line per order (228 total).
- **Fleet dispatch utilization** = COUNT(`route_stops`) ÷ COUNT(`fleet_vehicles`). Operational load is 2.0 stops per vehicle across 4 active vehicles.

## 3. Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `COMPLETED` | Task, wave, or shipment successfully processed. | Yes |
| `IN_TRANSIT` | Goods dispatched via fleet vehicles on active route stops. | Yes |
| `STAGED` | Replenishment picks consolidated at dock staging; pending line-haul. | No |
| `CANCELLED` | Order or movement voided prior to wave release. | No |

## 4. Reporting Caveats

- `dc_daily_throughput` contains exactly 19 rows, capturing one summary row per day between 2026-08-01 and 2026-08-19.
- Outbound shipments (`shipments_to_stores`) and shipment lines (`shipment_lines`) match replenishment volume 1:1 at exactly 228 rows each.
- Inbound purchase orders (`purchase_orders`, 34 rows) conclude on 2026-08-18, while goods receipts (`goods_receipts`, 304 rows) extend to 2026-08-19.
- Scheduled line-haul routes cover 8 specific stops; transfers to remaining locations from the 26 total network stores operate outside standard routes.