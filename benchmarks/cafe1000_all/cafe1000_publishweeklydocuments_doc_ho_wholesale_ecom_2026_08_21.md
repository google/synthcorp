# Head Office Wholesale and E-Commerce Report - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Wholesale Account | B2B commercial entity registered in `wholesale_accounts` (40 accounts total). |
| Fulfillment Shipment | Dispatch record in `wholesale_shipments` linked to fulfilled order lines and `finished_goods_movements`. |
| Subscription Cycle | Automated order generation event logged in `subscription_cycles` (895 recorded cycles). |
| Web Payment | Captured transaction row in `web_payments` settling an e-commerce order basket. |

## 2. Bespoke Metrics & Thresholds

- **Wholesale Fulfillment Revenue** = SUM(`wholesale_orders.total_amount`); totals $59,100.00 across 197 orders (average ticket: $300.00).
- **Wholesale Line Item Depth** = COUNT(`wholesale_order_lines.line_id`) ÷ COUNT(DISTINCT `wholesale_orders.order_id`); tracks to 309 lines across 197 orders (1.57 lines/order, $60.00 average line).
- **Web Order Revenue** = SUM(`web_orders.total_amount`); totals $38,493.00 across 788 web orders ($48.85 average ticket).
- **Subscription Dispatch Rate** = COUNT(`subscription_shipments.shipment_id`) ÷ COUNT(`subscription_cycles.cycle_id`); strict 1.0 fulfillment ratio (895 shipments across 895 cycles).

## 3. Tier and Entity Encodings

| Stored value | Meaning | Counts toward report |
| --- | --- | --- |
| `wholesale_price_tiers` (3 rows) | Commercial contract tier governing wholesale price list items. | Yes |
| `subscription_plans` (3 rows) | Recurring subscription tier configurations ($59.00 total catalog price). | Yes |
| `packaging_lots` (42 rows) | Approved finished roast packaging production lots. | Yes |
| `roast_batches` (7 rows) | Production roasts completed between 2026-08-02 and 2026-08-20. | Yes |

## 4. Reporting Caveats

- Warehouse extract cuts off at simulation timestamp 2026-08-21 17:00:00; operational activity between 17:00:00 and 18:00:00 is omitted.
- Dimensional warehouse table `fct_wholesale_orders` only covers 118 rows ($35,400.00) from 2026-08-08 to 2026-08-20; use base `wholesale_orders` for complete 197-order week totals.
- Web payment receipts ($44,620.00) exceed web order items gross amount ($38,493.00) due to shipping and handling surcharges.
- Active customer subscription registry contains 1,200 `subscriptions`, but only 895 have processed an active fulfillment cycle.