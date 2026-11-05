# Head Office Wholesale and E-Commerce Report - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Wholesale Order | Commercial order in `wholesale_orders`; 66 orders totaling $19,800.00 across 40 accounts. |
| Wholesale Shipment | Delivery fulfillment in `wholesale_shipments`; 66 shipments recorded. |
| Web Order | E-commerce transaction in `web_orders`; 257 orders placed by 1,200 web customers. |
| Subscription Cycle | Scheduled recurring order in `subscription_cycles`; 301 cycles across 3 subscription plans. |

## Metric Formulas and Thresholds

- **Wholesale Fulfillment Rate** = COUNT(`wholesale_shipments.shipment_id`) ÷ COUNT(`wholesale_orders.order_id`); threshold is 1.00 (current: 66 ÷ 66).
- **Wholesale Average Ticket** = SUM(`wholesale_orders.total_amount`) ÷ COUNT(`wholesale_orders.order_id`); threshold is $300.00 ($19,800.00 gross across 66 orders).
- **Subscription Cycle Fulfillment** = COUNT(`subscription_shipments.shipment_id`) ÷ COUNT(`subscription_cycles.cycle_id`); threshold is 1.00 (current: 301 ÷ 301).
- **Web Payment Realization** = SUM(`web_payments.amount`) ÷ COUNT(`web_orders.order_id`); realized average is $56.71 ($14,575.50 across 257 payments).

## Reporting Caveats

- Simulation database state is captured at 2026-08-07 17:00:00, exactly one hour prior to the report cutoff of 2026-08-07 18:00:00.
- `wholesale_credit_memos` and `web_refunds` contain 0 rows; gross and net figures remain equal across the operational window 2026-08-01 to 2026-08-07.
- `finished_goods_inventory` tracks 14 lots and 66 movements in `finished_goods_movements`, reconciling 1:1 with 66 wholesale shipments.
- Latest entry in `shipment_tracking_events` is 2026-08-07 06:00:00; final subscription dispatches between 06:00:00 and 17:00:00 lack carrier checkpoint scans.