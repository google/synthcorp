# Head Office Wholesale and E-Commerce Report - Week Ending 2026-08-28 18:00:00

Operational window 2026-08-01 through 2026-08-28 17:00:00 covering 40 wholesale accounts, 1,200 web customers, and 3 subscription plans.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Wholesale Order | Bulk coffee transaction in `wholesale_orders`; billed via `wholesale_invoices`. |
| Active Subscription | Recurring coffee schedule in `subscriptions` linked to a plan in `subscription_plans`. |
| Subscription Cycle | Generation event in `subscription_cycles` triggering a physical shipment. |
| Packaging Run | Production batch in `packaging_runs` outputting lots into `finished_goods_inventory`. |

## 2. Bespoke Metrics & Thresholds

- **Wholesale Order Fulfillment** = COUNT(`wholesale_shipments.shipment_id`) ÷ COUNT(`wholesale_orders.order_id`). Target 1.00; achieved 245 ÷ 245 (100.0%, $73,500.00 gross value).
- **Wholesale Line Average** = SUM(`wholesale_order_lines.amount`) ÷ COUNT(`wholesale_order_lines.line_id`). Exactly $22,980.00 ÷ 383 lines = $60.00/line.
- **Web Order Average Ticket** = SUM(`web_orders.total_amount`) ÷ COUNT(`web_orders.order_id`). Exactly $51,123.00 ÷ 1,042 orders = $49.06.
- **Subscription Cycle Fulfillment** = COUNT(`subscription_shipments.shipment_id`) ÷ COUNT(`subscription_cycles.cycle_id`). Achieved 1,183 ÷ 1,183 (100.0%).

## 3. Status Encodings & Categories

| Stored value | Meaning | Counts toward active metrics |
| --- | --- | --- |
| `wholesale_price_tiers` (3 rows) | Volume pricing brackets for wholesale accounts. | Yes |
| `subscription_plans` (3 rows) | Published consumer tiers totaling $59.00 catalog rate. | Yes |
| `quality_holds` (0 rows) | Quarantined inventory lots blocked from fulfillment. | No |
| `wholesale_credit_memos` (0 rows) | Billed invoice reversals or allowances. | No |

## 4. Reporting Caveats

- Warehouse modeling lags operational inputs: `fct_wholesale_orders` captures 173 orders ($51,900.00) spanning 20260808–20260827, whereas raw operational tables record 245 completed orders ($73,500.00).
- Payment settlements in `web_payments` ($59,245.50 across 1,042 records) exceed `web_orders` merchandise gross ($51,123.00) due to shipping and tax lines; `web_refunds` is 0.
- `shipment_tracking_events` records terminate at 2026-08-28 06:00:00; subscription cycles dispatched after 06:00:00 lack transit updates.
- As of the 2026-08-28 17:00:00 simulation timestamp, zero records exist for the 17:00:00–18:00:00 report close window.