# DC Daily Throughput Operational Reference — 2026-08-21

Operational status at 2026-08-21 16:00:00 across primary DC facility operations, store replenishment, and line-haul dispatches.

## Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inbound supplier receipt recorded in `dc_receipts` and matched against `dc_receipt_lines`. |
| Putaway | Physical movement from receiving dock to storage bins tracked in `dc_putaways`. |
| Pick Wave | Warehouse picking batch run logged in `pick_waves`. |
| Replenishment Dispatch | Scheduled retail store order delivery recorded in `shipments_to_stores`. |

## Bespoke Metric Formulas & Thresholds

- **Putaway Completion Rate** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipts`). Operating threshold is 1.0 (57 putaways completed against 57 receipts).
- **Pick Wave Execution Rate** = COUNT(`pick_tasks`) ÷ SUM(`store_replenishment_lines`). Operational threshold is 1.0 (251 pick tasks executed for 251 replenishment order lines).
- **Store Fill Rate** = COUNT(`shipment_lines`) ÷ COUNT(`store_replenishment_lines`). Threshold is 1.0 (251 shipment lines dispatched against 251 requested order lines).
- **Wholesale Dispatch Ratio** = COUNT(`wholesale_shipments`) ÷ COUNT(`wholesale_orders`). Threshold is 1.0 (197 shipments dispatched against 197 orders totaling $59,100.00).

## DC Status and Entity Encodings

| Stored Entity / Code | Meaning | Active DC Count |
| --- | --- | --- |
| `dc_locations` | Active distribution centre facilities | 1 |
| `dc_zones` | Operating DC warehouse storage and dock zones | 6 |
| `dc_bins` | Configured DC storage bin locations | 120 |
| `fleet_vehicles` | Dedicated outbound replenishment fleet | 4 |
| `delivery_routes` | Fixed store replenishment routing schedules | 3 |
| `route_stops` | Scheduled delivery stop points across active routes | 8 |

## Operational Reporting Caveats

- Operating window spans 2026-08-01 through 2026-08-21; table `dc_daily_throughput` contains exactly 21 daily rows.
- Store replenishment route tracking covers 8 `route_stops` across 3 `delivery_routes`; any other destination relies on external line-haul transport.
- Wholesale order dispatches (197 `wholesale_shipments`) are staged separately from store replenishment runs (251 `shipments_to_stores`).
- Unified movement fact table `fct_inventory_movements` (2,294 rows) covers 20260808 to 20260820; intraday 2026-08-21 movements reside in transactional DC tables.