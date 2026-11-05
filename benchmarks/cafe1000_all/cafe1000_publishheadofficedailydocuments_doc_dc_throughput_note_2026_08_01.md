# Head Office DC Daily Throughput Reference (2026-08-01 16:00:00)

Throughput log for facility `dc_locations` = 1 covering operations up to 2026-08-01 16:00:00 across 6 `dc_zones` and 120 `dc_bins`.

## 1. Distribution Terminology

| Term | Definition |
| --- | --- |
| Inbound Receipt | Inbound stock verified at dock; logged in `dc_receipts` (3 rows) and `dc_receipt_lines` (3 rows). |
| Putaway Movement | Bin staging transfer from receiving dock into storage bins logged in `dc_putaways` (3 rows). |
| Pick Wave | Consolidated store order fulfillment batch released as `pick_waves` (1 row) across 11 `pick_tasks`. |
| Store Replenishment Dispatch | Outbound dispatch logged in `shipments_to_stores` (11 rows) across 11 `shipment_lines`. |
| Scheduled Delivery Route | Outbound transit path logged in `delivery_routes` (3 rows) serving 8 `route_stops`. |

## 2. Metric Formulas and Thresholds

- **Putaway Execution Rate** = COUNT(`dc_putaways`) ÷ COUNT(`dc_receipts`). Stored value is 1.0 (3 putaways completed for 3 receipts across 40 `dc_inventory` records).
- **Pick Wave Workload Density** = COUNT(`pick_tasks`) ÷ COUNT(`pick_waves`). Stored ratio is 11.0 (11 tasks consolidated into 1 wave).
- **Replenishment Fulfillment Rate** = COUNT(`shipment_lines`) ÷ COUNT(`store_replenishment_lines`). Stored value is 1.0 (11 lines shipped against 11 order lines).
- **Route Stop Density** = COUNT(`route_stops`) ÷ COUNT(`delivery_routes`). Reads 2.67 stops per route across 4 available `fleet_vehicles`.

## 3. Reporting Caveats

- Outbound store dispatches (`shipments_to_stores` = 11) serviced 11 active replenishment orders on 2026-08-01, leaving 9 of the 20 total `stores` unreplenished on this run.
- Subscription orders (`subscription_shipments` = 43) generated 43 `shipment_tracking_events` at 2026-08-01 13:00:00 via dedicated carriers, separate from internal fleet store routes.
- Commercial wholesale line-haul dispatches (`wholesale_shipments` = 11, totaling $3,300.00 across 11 `wholesale_orders`) operate independently of DC internal store delivery routes.
- The single summary row in `dc_daily_throughput` aggregates operations strictly between day open and 2026-08-01 16:00:00.