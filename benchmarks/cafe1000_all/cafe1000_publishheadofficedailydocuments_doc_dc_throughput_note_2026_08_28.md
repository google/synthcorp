# DC Daily Throughput Reference Note — 2026-08-28 16:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Putaway | Confirmed inventory movement from dock receiving to a designated bin in `dc_bins` (120 total bins across 6 `dc_zones`). |
| Pick Wave | Batched order release cycle recorded in `pick_waves` (28 waves completed between 2026-08-01 and 2026-08-28). |
| Replenishment Order | Store-level inventory demand recorded in `store_replenishment_orders` (344 orders, 344 lines). |
| Route Stop | Scheduled replenishment delivery drop recorded in `route_stops` (8 stops across 3 `delivery_routes`). |

## Metric Formulas and Thresholds

- **Putaway Completion Ratio** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipt_lines`). Target is 1.00; operating at 1.00 (76 completed putaways for 76 receipt lines across 76 receipts).
- **Wave Fulfillment Rate** = COUNT(`pick_tasks`) ÷ COUNT(`store_replenishment_lines`). Target is 1.00; operating at 1.00 (344 tasks executed for 344 order lines).
- **Replenishment Dispatch Rate** = COUNT(`shipments_to_stores`) ÷ COUNT(`store_replenishment_orders`). Target is 1.00; operating at 1.00 (344 dispatches generated for 344 replenishment orders).
- **Line-Haul Outbound Ratio** = COUNT(`wholesale_shipments`) ÷ COUNT(`wholesale_orders`). Target is 1.00; operating at 1.00 (245 shipments fulfilling 245 orders valued at $73,500.00).

## Reporting Caveats

- Outbound store dispatches serve 26 stores using a fleet of 4 `fleet_vehicles` assigned across 3 `delivery_routes` and 8 `route_stops`.
- `dc_daily_throughput` captures 28 daily summary records spanning the operational window from 2026-08-01 to 2026-08-28 16:00:00.
- All wholesale carrier handoffs track 1:1 against inventory decrements: 245 `wholesale_shipments` match exactly 245 `finished_goods_movements`.
- Distribution centre inventory records (`dc_inventory`) track exactly 40 active product SKU items.