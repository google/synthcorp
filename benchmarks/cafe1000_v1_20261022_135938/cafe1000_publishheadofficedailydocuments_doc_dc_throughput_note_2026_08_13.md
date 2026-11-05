# DC Daily Throughput Reference Note — 2026-08-13 16:00:00

Throughput tracking across 1 DC location, 6 zones, 120 bins, and 40 inventory SKUs for operations running 2026-08-01 through 2026-08-13.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inward delivery from PO line; recorded in `dc_receipts` (36 rows) and `dc_receipt_lines` (36 rows). |
| Putaway | Confirmed transfer from DC receiving dock to `dc_bins`; tracked in `dc_putaways` (36 rows). |
| Pick Wave | Batched order release grouping store orders; recorded in `pick_waves` (13 total runs). |
| Store Replenishment | Outbound store restock via `store_replenishment_orders` (158 orders, 158 lines). |
| Line-Haul Handoff | Outbound pallet transfers mapped to 3 `delivery_routes`, 8 `route_stops`, and 4 `fleet_vehicles`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Putaway Completion Rate** = `COUNT(dc_putaways.id)` ÷ `COUNT(dc_receipt_lines.id)`; operational threshold is 1.00 (current DC totals: 36 putaways ÷ 36 receipt lines = 100%).
- **Pick Wave Execution Progress** = `COUNT(pick_tasks.id)` ÷ `COUNT(store_replenishment_lines.id)`; DC target is 1.00 (158 tasks fulfilled across 13 waves for 158 replenishment lines).
- **Store Fill Rate** = `COUNT(shipment_lines.id)` ÷ `COUNT(store_replenishment_lines.id)`; must equal 100% (158 lines shipped across 158 store orders).
- **Throughput Daily Run Rate** = `COUNT(dc_daily_throughput.id)` logged across active DC days (exactly 13 throughput records between 2026-08-01 and 2026-08-13).

## 3. Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `CONFIRMED` | Supplier receipt accepted into dock (`dc_receipts`, 36 rows). | Yes |
| `COMPLETED` | Bins slotted and putaway signed off (`dc_putaways`, 36 rows). | Yes |
| `RELEASED` | Batched pick wave dispatched to DC floor (`pick_waves`, 13 waves). | Yes |
| `DISPATCHED` | Replenishment shipment handed off to route vehicle (`shipments_to_stores`, 158 rows). | Yes |

## 4. Reporting Caveats

- Fleet capacity is fixed at 4 `fleet_vehicles` serving 8 `route_stops` across 3 active `delivery_routes`; extra runs must split existing routes.
- Cross-dock and store replenishment records match 1:1 on line items (158 replenishment lines to 158 shipment lines).
- Inbound goods receipts from external suppliers total 208 receipts (624 lines) in purchasing logs, whereas DC receiving dock manifests specifically track 36 direct `dc_receipts`.
- Wholesale channel shipments (`wholesale_shipments`, 122 records) bypass store replenishment waves and route handoffs.