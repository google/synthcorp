# Distribution Centre Daily Throughput Reference — 2026-08-07 16:00:00

Throughput metrics and dispatch logs for DC facility 1 across 6 DC zones, 120 bins, and 4 fleet vehicles for 2026-08-01 through 2026-08-07.

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Staged inbound delivery row in `dc_receipts`; matched 1:1 with `dc_receipt_lines`. |
| Putaway | Relocation of received goods into `dc_bins`, logged in `dc_putaways`. |
| Pick Wave | Grouped replenishment batch in `pick_waves` releasing tasks across DC inventory. |
| Replenishment Dispatch | Outbound shipment in `shipments_to_stores` fulfilling `store_replenishment_orders`. |

## Bespoke Metric Formulas

- **Putaway Completion Rate** = `COUNT(dc_putaways.id)` ÷ `COUNT(dc_receipt_lines.id)`. Baseline target is 1.00; reads 21 putaways against 21 receipt lines.
- **Wave Execution Ratio** = `COUNT(pick_tasks.id)` ÷ `COUNT(pick_waves.id)`. Measures pick task density across 7 pick waves (86 pick tasks total).
- **Replenishment Fill Rate** = `COUNT(shipments_to_stores.id)` ÷ `COUNT(store_replenishment_orders.id)`. Measures store dispatch fulfillment (86 shipments vs 86 orders).
- **Route Stop Density** = `COUNT(route_stops.id)` ÷ `COUNT(delivery_routes.id)`. Measures delivery stop allocation across the 3 scheduled delivery routes (8 total stops).

## Operational Encodings & Entity Counts

| Table / Entity | Scope / Operation | Stored Count | Counts toward Throughput |
| --- | --- | --- | --- |
| `dc_receipts` | Inbound supplier gate receipts | 21 rows | Yes |
| `dc_putaways` | Stored bin confirmations across 120 bins | 21 rows | Yes |
| `pick_waves` | Batch order release waves (2026-08-01–2026-08-07) | 7 rows | Yes |
| `store_replenishment_orders` | Store branch inventory requests | 86 rows | Yes |
| `shipments_to_stores` | Manifested outbound replenishment runs | 86 rows | Yes |
| `wholesale_shipments` | Line-haul commercial accounts handoff | 66 rows | Yes |

## Reporting Caveats

- Inbound direct-to-store receipts in `goods_receipts` (112 rows) bypass the DC and must not be aggregated into DC dock throughput.
- All 86 `store_replenishment_orders` map 1:1 to single line items in `store_replenishment_lines` and `shipment_lines`.
- Subscription delivery handoffs (`subscription_shipments` = 301) represent parcel carrier drops and operate outside the 3 fleet delivery routes.
- The reporting window covers exactly 7 daily DC rollups (`dc_daily_throughput` = 7 rows) ending at simulation cutoff 2026-08-07 16:00:00.