# DC Receiving and Replenishment SOP

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean inventory tracked in `green_coffee_lots` (4 active lots received 2026-07-25 to 2026-07-28). |
| DC Storage Bin | Designated storage location in `dc_bins` (120 bins mapped across 6 `dc_zones` within 1 facility in `dc_locations`). |
| Replenishment Par | Target inventory level maintained in `par_levels` (320 records across 20 `stores`). |
| Scheduled Dispatch | Outbound delivery sequence traversing 3 `delivery_routes` and 8 `route_stops` via 4 `fleet_vehicles`. |

## 2. Operational Metrics

- **Roast Shrinkage Factor** = (`batch_green_weight` − `batch_roasted_weight`) ÷ `batch_green_weight`. Permitted operational range is 0.14 to 0.22 per `roast_profiles`.
- **Replenishment Order Fill Rate** = SUM(`shipment_lines.shipped_qty`) ÷ SUM(`store_replenishment_lines.requested_qty`). Target SLA threshold is 0.98.
- **Inbound Line PO Value** = SUM(`purchase_order_lines.line_total`) ÷ COUNT(`purchase_order_lines.line_id`). Baseline averages $2.02 per line ($97.20 total across 48 lines on 2026-08-01).
- **DC Inventory Coverage** = COUNT(DISTINCT `dc_inventory.product_id`) ÷ COUNT(DISTINCT `products.product_id`). DC holds 40 tracked products against 40 global catalog products (1.00 ratio).

## 3. Reporting Caveats

- As of simulation timestamp 2026-08-01 05:00:00, execution tables `dc_receipts`, `dc_receipt_lines`, `dc_putaways`, `store_replenishment_orders`, and `shipments_to_stores` contain 0 records.
- Inbound receiving pipeline consists of 16 pending `purchase_orders` dated 2026-08-01 totaling $4,520.00 (average $282.50 per PO) across 48 `purchase_order_lines`.
- Green coffee supply is restricted to 4 records in `green_coffee_lots` roasting across 6 configured `roast_profiles`.
- Outbound replenishment dispatch operates exclusively over 3 `delivery_routes`, 8 `route_stops`, and 4 `fleet_vehicles` serving 20 company and franchised stores.