# Head Office Wholesale and E-Commerce Report - Week Ending 2026-08-14 18:00:00

Operational baseline: 133 wholesale orders ($39,900.00 gross revenue), 520 web orders ($25,428.00 gross revenue), 1,200 subscriptions, and 599 subscription shipments through simulation timestamp 2026-08-14 17:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Wholesale Order | A single record in `wholesale_orders`; average value is $300.00 across 204 line items. |
| Web Subscription | An active or recurring profile in `subscriptions` (1,200 accounts across 3 `subscription_plans`). |
| Subscription Cycle | Generated replenishment run in `subscription_cycles` (599 cycles recorded, 212 in analytics mart). |
| Roasted Batch | Production run from `roast_batches` (5 batches recorded) tied to `roast_profiles` (6 active profiles). |

## Bespoke Metric Formulas and Thresholds

- **Wholesale Fulfillment Rate** = COUNT(`wholesale_shipments.shipment_id`) ÷ COUNT(`wholesale_orders.order_id`); equals 1.00 (133 shipments across 133 orders).
- **Average Wholesale Order Value (AOV)** = SUM(`wholesale_orders.gross_amount`) ÷ COUNT(`wholesale_orders.order_id`); baseline is exactly $300.00.
- **Web Subscription Cycle Conversion** = COUNT(`subscription_shipments.shipment_id`) ÷ COUNT(`subscription_cycles.cycle_id`); equals 1.00 (599 shipments for 599 cycles).
- **Web Payment Capture Ratio** = SUM(`web_payments.amount`) ÷ SUM(`web_orders.order_total`); equals $29,511.00 ÷ $25,428.00 ($56.75 payment ticket vs $48.90 order ticket).

## Status Code and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `wholesale_orders` | 133 total wholesale transactions, dated 2026-08-01 to 2026-08-14 | Yes |
| `wholesale_invoices` | 133 total billing documents totaling $39,900.00 ($37,425.00 synced in QBO) | Yes |
| `fct_wholesale_orders` | 56 warehouse-staged wholesale records for current weekly scope | Yes |
| `subscription_plans` | 3 distinct recurring plans with mean plan price of $19.67 | Yes |

## Reporting Caveats

- `wholesale_invoices` records 133 head-office rows ($39,900.00), while `stg_qbo_invoices` contains only 57 lines ($16,065.00) due to downstream sync windows starting 2026-08-08.
- Warehouse mart `fct_wholesale_orders` captures 56 orders ($16,800.00) between 2026-08-08 and 2026-08-13, excluding unbatched orders from 2026-08-14.
- `web_payments` total ($29,511.00) exceeds `web_orders` total ($25,428.00) by $4,083.00 because captured payments include recurring subscription processing fees.
- All 133 `finished_goods_movements` correspond exactly to wholesale fulfillment dispatches between 2026-08-01 and 2026-08-14.