# DC Daily Throughput Reference — 2026-08-05

Operational tracking for Head Office Distribution Centre (`dc_locations` = 1) across 6 `dc_zones` and 120 `dc_bins` through 2026-08-05 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| DC Receipt | Inbound dock delivery logged in `dc_receipts` (16 total rows, 16 `dc_receipt_lines`). |
| Putaway | Confirmed inventory transfer from dock staging to bin storage (`dc_putaways` = 16 rows). |
| Pick Wave | Batched store replenishment release cycle recorded in `pick_waves` (5 rows across 2026-08-01 to 2026-08-05). |
| Replenishment Order | Store demand request logged in `store_replenishment_orders` (61 orders, 61 `store_replenishment_lines`). |
| Line-Haul Handoff | Dispatched store delivery via 4 `fleet_vehicles` over 3 `delivery_routes` and 8 `route_stops`. |

## Metrics & Thresholds

- **Receipt Putaway Rate** = COUNT(`dc_putaways.id`) ÷ COUNT(`dc_receipt_lines.id`); current baseline is 1.0 (16 putaways / 16 receipt lines).
- **Replenishment Fill Completion** = COUNT(`shipments_to_stores.id`) ÷ COUNT(`store_replenishment_orders.id`); fully allocated at 1.0 (61 shipments / 61 orders).
- **Pick Task Wave Density** = COUNT(`pick_tasks.id`) ÷ COUNT(`pick_waves.id`); stands at 12.2 tasks/wave (61 tasks across 5 waves).
- **Daily Throughput Tracking** = Recorded in `dc_daily_throughput` (5 daily records, 2026-08-01 through 2026-08-05); SLA alert triggers if daily wave completion < 1.0.

## Operational Encodings

| Stored Value | Meaning | Counts Toward Outbound Volume |
| --- | --- | --- |
| `STORE_REPLENISHMENT` | Scheduled store fulfillment dispatch (`shipments_to_stores` = 61 rows). | Yes |
| `WHOLESALE_SHIPMENT` | Outbound B2B wholesale order routing (`wholesale_shipments` = 49 rows). | Yes |
| `SUBSCRIPTION_SHIPMENT` | Direct-to-consumer recurring fulfillment (`subscription_shipments` = 215 rows). | No |
| `FINISHED_GOODS_MOVE` | Internal warehouse movement (`finished_goods_movements` = 49 rows). | No |

## Reporting Caveats

- `shipment_tracking_events` (215 rows) spans 2026-08-01 13:00:00 to 2026-08-05 06:00:00; handoffs after 06:00:00 require the evening carrier manifest pull.
- Fleet routing metrics reflect 3 active `delivery_routes` servicing 8 `route_stops`, covering 20 total operating stores (`stores` = 20) on rolling alternate-day rotations.
- Cross-dock movements that bypass `dc_bins` do not generate a `dc_putaways` entry.